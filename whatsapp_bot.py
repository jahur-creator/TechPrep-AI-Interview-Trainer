"""WhatsApp channel (Twilio Sandbox) for TechPrep AI.

Run:   python whatsapp_bot.py          (listens on port 5000)
Expose: ngrok http 5000, then paste  https://<id>.ngrok-free.app/whatsapp
        into Twilio Console > Messaging > Try it out > WhatsApp Sandbox settings
        ("When a message comes in").
"""
from xml.sax.saxutils import escape

from flask import Flask, Response, request

import config
import db
from agent import InterviewAgent
from llm import GraniteLLM
from rag import Retriever, load_kb

app = Flask(__name__)
_KB, _LLM = None, None
SESSIONS = {}
ROLE_MENU = list(config.ROLES)
LEVELS = {"1": "Fresher (0-1 yr)", "2": "Experienced (1-3 yrs)"}
MAX_LEN = 1500  # WhatsApp/Twilio message limit is 1600 characters


def _deps():
    global _KB, _LLM
    if _KB is None:
        _KB, _LLM = Retriever(load_kb(config.KB_DIR)), GraniteLLM()
    return _KB, _LLM


def _menu():
    lines = ["👋 *TechPrep AI* - your interview trainer.", "Choose your target role (reply with a number):"]
    lines += [f"{i}. {r}" for i, r in enumerate(ROLE_MENU, 1)]
    return "\n".join(lines)


def _question_text(q):
    return (f"*Question {q['number']}/{q['total']}* ({config.TOPIC_LABELS.get(q['topic'], q['topic'])}, "
            f"{q['difficulty']})\n{q['question']}\n\n_Reply with your answer._")


def _feedback_text(fb):
    parts = [f"*Score: {fb['score']}/10*"]
    parts += [f"✅ {s}" for s in fb["strengths"]]
    parts += [f"⚠️ {s}" for s in fb["improvements"]]
    parts.append(f"💡 {fb['follow_up']}")
    ans = fb["model_answer"]
    parts.append(f"📖 *Model answer:* {ans[:450]}{'...' if len(ans) > 450 else ''}")
    return "\n".join(parts)


def handle_message(sender: str, body: str, profile_name: str = "") -> str:
    """Pure function (easy to test): returns the reply text for one incoming message."""
    text = (body or "").strip()
    low = text.lower()
    st = SESSIONS.get(sender)
    if low in {"hi", "hello", "start", "menu", "restart", "reset", "stop"} or st is None:
        SESSIONS[sender] = {"stage": "role"}
        return _menu()
    if low == "help":
        return "Commands: *start* (new interview), *stop* (quit). Otherwise answer the question shown."

    if st["stage"] == "role":
        if text.isdigit() and 1 <= int(text) <= len(ROLE_MENU):
            st["role"], st["stage"] = ROLE_MENU[int(text) - 1], "level"
            return "Experience level?\n1. Fresher (0-1 yr)\n2. Experienced (1-3 yrs)"
        return "Please reply with a role number.\n" + _menu()

    if st["stage"] == "level":
        if text not in LEVELS:
            return "Please reply 1 (Fresher) or 2 (Experienced)."
        kb, llm = _deps()
        st["level"] = LEVELS[text]
        st["name"] = profile_name or "WhatsApp user"
        st["agent"] = InterviewAgent(kb, llm, st["name"], st["role"], st["level"], "", 5)
        st["stage"] = "interview"
        return "Great! 5 questions, including an HR round. Let's begin.\n\n" + _question_text(st["agent"].next_question())

    if st["stage"] == "interview":
        agent = st["agent"]
        fb = agent.evaluate(text)
        reply = _feedback_text(fb)
        if agent.done:
            sm = agent.summary()
            db.save_session(st["name"], agent.role, agent.level, "whatsapp", agent.turns)
            reply += (f"\n\n🏁 *Interview complete: {sm['verdict']}* (avg {sm['average']}/10)\n"
                      + "\n".join(f"• {t}" for t in sm["tips"][:3]) + "\n\nSend *start* to practise again.")
            st["stage"] = "done"
        else:
            reply += "\n\n" + _question_text(agent.next_question())
        return reply

    return "Send *start* to begin a new interview."


def _valid_signature() -> bool:
    """Optional Twilio signature check. Enable with TWILIO_VALIDATE=true and TWILIO_AUTH_TOKEN."""
    if config.get("TWILIO_VALIDATE", "false").lower() != "true":
        return True
    try:
        from twilio.request_validator import RequestValidator
        return RequestValidator(config.get("TWILIO_AUTH_TOKEN")).validate(
            request.url, request.form.to_dict(), request.headers.get("X-Twilio-Signature", ""))
    except Exception:
        return False


@app.route("/whatsapp", methods=["POST"])
def whatsapp():
    if not _valid_signature():
        return Response("Forbidden", status=403)
    reply = handle_message(request.form.get("From", "unknown"), request.form.get("Body", ""),
                           request.form.get("ProfileName", ""))[:MAX_LEN]
    xml = f'<?xml version="1.0" encoding="UTF-8"?><Response><Message>{escape(reply)}</Message></Response>'
    return Response(xml, mimetype="application/xml")


@app.route("/health")
def health():
    return {"status": "ok"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(config.get("PORT", "5000")))
