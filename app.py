"""TechPrep AI - Streamlit web UI.  Run:  streamlit run app.py"""
import streamlit as st

import config
import db
from agent import InterviewAgent
from llm import GraniteLLM
from rag import Retriever, load_kb

st.set_page_config(page_title="TechPrep AI", page_icon="🎯", layout="wide")
st.markdown(f"<style>{(config.BASE_DIR / 'style.css').read_text()}</style>", unsafe_allow_html=True)


@st.cache_resource
def get_kb():
    return Retriever(load_kb(config.KB_DIR))


@st.cache_resource
def get_llm():
    return GraniteLLM()


kb, llm = get_kb(), get_llm()
S = st.session_state
for key, default in [("agent", None), ("question", None), ("feedback", None), ("saved", False), ("name", "")]:
    S.setdefault(key, default)

# ---------------- sidebar ----------------
with st.sidebar:
    st.title("🎯 TechPrep AI")
    st.caption("Autonomous Technical Interview Trainer Agent")
    if llm.available:
        st.success(f"IBM watsonx.ai connected\n\n`{config.WATSONX_MODEL_ID()}`")
    else:
        st.warning("Offline demo mode: keyword scoring only. Add IBM credentials in `.env` to enable Granite grading.")
        if llm.last_error:
            st.caption(f"Reason: {llm.last_error}")
    st.metric("Knowledge-base questions", len(kb.entries))
    st.caption("Built for the AICTE - IBM SkillsBuild Internship 2026 (Problem Statement 22).")


def reset():
    for k in ("agent", "question", "feedback"):
        S[k] = None
    S["saved"] = False


tab_i, tab_p, tab_h = st.tabs(["🎤 Mock Interview", "📈 My Progress", "🧠 How the agent thinks"])

# ---------------- interview ----------------
with tab_i:
    agent = S["agent"]
    if agent is None:
        st.subheader("Set up your interview")
        with st.form("setup"):
            name = st.text_input("Your name", value=S["name"])
            role = st.selectbox("Target role", list(config.ROLES))
            level = st.selectbox("Experience level", ["Fresher (0-1 yr)", "Experienced (1-3 yrs)"])
            n = st.slider("Number of questions", 3, 8, 5)
            resume = st.text_area("Paste your resume or skills (optional, used to tailor topics)", height=120)
            go = st.form_submit_button("Start interview")
        if go:
            S["name"] = name.strip() or "Candidate"
            S["agent"] = InterviewAgent(kb, llm, S["name"], role, level, resume, n)
            S["question"] = S["agent"].next_question()
            S["feedback"], S["saved"] = None, False
            st.rerun()
    else:
        q, fb = S["question"], S["feedback"]
        if agent.done and fb is None:
            q = None
        if q is not None:
            st.progress((q["number"] - 1) / q["total"], text=f"Question {q['number']} of {q['total']}")
            st.markdown(f"<div class='qcard'><span class='tag'>{config.TOPIC_LABELS.get(q['topic'], q['topic'])}</span>"
                        f"<span class='tag'>{q['difficulty']}</span><h3>{q['question']}</h3></div>", unsafe_allow_html=True)
        if fb is None and q is not None:
            with st.form("answer", clear_on_submit=True):
                ans = st.text_area("Your answer", height=160, placeholder="Type your answer as you would say it in an interview...")
                sub = st.form_submit_button("Submit answer")
            if sub:
                S["feedback"] = agent.evaluate(ans)
                st.rerun()
        elif fb is not None:
            c1, c2 = st.columns([1, 3])
            c1.metric("Score", f"{fb['score']}/10")
            c1.caption(f"Next difficulty: **{fb['next_difficulty']}**")
            with c2:
                for s in fb["strengths"]:
                    st.success(s)
                for s in fb["improvements"]:
                    st.warning(s)
                st.info(fb["follow_up"])
            with st.expander("Model answer (retrieved from knowledge base)"):
                st.write(fb["model_answer"])
                st.caption(f"Source: `{fb['source']}`  |  Graded by: {fb['mode']}")
            if agent.done:
                if not S["saved"]:
                    db.save_session(S["name"], agent.role, agent.level, "web", agent.turns)
                    S["saved"] = True
                sm = agent.summary()
                st.divider()
                st.subheader(f"Interview complete: {sm['verdict']}")
                st.metric("Average score", f"{sm['average']}/10")
                st.bar_chart(sm["by_topic"])
                if sm["coach_note"]:
                    st.info(sm["coach_note"])
                for t in sm["tips"]:
                    st.write("•", t)
                if st.button("Start a new interview"):
                    reset()
                    st.rerun()
            elif st.button("Next question ➜"):
                S["question"], S["feedback"] = agent.next_question(), None
                st.rerun()

# ---------------- progress ----------------
with tab_p:
    who = st.text_input("Candidate name", value=S["name"], key="who")
    hist = db.history(who) if who else []
    if not hist:
        st.info("No saved sessions yet. Complete an interview to see your progress here.")
    else:
        st.line_chart({"Average score": [h["avg_score"] for h in hist]})
        st.dataframe(hist)
        st.subheader("Weakest topics first")
        st.dataframe(db.topic_stats(who))

# ---------------- how it works ----------------
with tab_h:
    st.markdown("""
**Agent loop (ReAct style):** Thought → Action → Observation, repeated for every question.

1. **Plan** the rounds from your role and resume (technical rounds + an HR round).
2. **Retrieve** a question from the RAG knowledge base (BM25 search) at the current difficulty.
3. **Evaluate** your answer: IBM Granite grades it against the retrieved model answer, and a keyword-coverage
   guardrail stops the model from over-scoring ungrounded answers.
4. **Adapt**: score ≥ 7 raises difficulty, score ≤ 4 lowers it.
""")
    if S["agent"] is not None:
        st.subheader("Live reasoning trace")
        for t in S["agent"].trace:
            st.markdown(f"`{t['step']:02d}` **{t['kind']}**: {t['text']}")
