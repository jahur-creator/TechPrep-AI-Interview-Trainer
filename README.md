# 🎯 TechPrep AI: Autonomous Technical Interview Trainer Agent

> AICTE - IBM SkillsBuild Internship 2026 (Edunet Foundation) · **Problem Statement 22: Interview Trainer Agent**
> Domain: Education / Placement & HR Tech · Built with **IBM watsonx.ai (IBM Granite)** and **IBM Bob**

## Problem
Students rarely get personalised, realistic interview practice. Generic question lists give no feedback,
so confidence stays low in placement drives.

## Solution
TechPrep AI is an agentic, **RAG-grounded** interview trainer. It builds an interview round plan from your target role
and resume, asks questions retrieved from a curated knowledge base (Python, SQL, DSA, Web Dev, HR), scores every answer
against a model answer with **IBM Granite**, gives feedback with a **source citation**, and **adapts difficulty** as you go.
It supports both **technical and soft-skill (HR/STAR)** rounds, tracks progress in SQLite, and is reachable through a
**Streamlit web app** and a **WhatsApp bot (Twilio Sandbox)**.

## Role of Agentic AI (ReAct loop)
| Step | What the agent does |
|---|---|
| Plan (Thought) | Chooses rounds from role + resume hints; ends with an HR round |
| Retrieve (Action) | BM25 search over `knowledge_base/` for an unseen question at the current difficulty |
| Evaluate (Observation) | Granite grades the answer as JSON; a keyword-coverage guardrail blends in and caps ungrounded scores |
| Adapt | score ≥ 7 → harder, ≤ 4 → easier; follow-up question suggested |
| Remember | Sessions and per-topic scores stored in SQLite for the Progress tab |

The full Thought/Action/Observation trace is shown live in the app's **"How the agent thinks"** tab.

## Architecture
![Architecture](docs/architecture.png)

## Project structure
```
app.py                Streamlit web UI
agent.py              ReAct-style interview agent (plan, retrieve, evaluate, adapt, summary)
rag.py                dependency-free BM25 retriever + knowledge-base loader
llm.py                IBM watsonx.ai / Granite client (offline fallback if no credentials)
db.py                 SQLite progress tracking
whatsapp_bot.py       Flask webhook for the Twilio WhatsApp Sandbox
config.py             env / Streamlit-secrets configuration
knowledge_base/       39 curated Q&A with keywords and model answers (python, sql, dsa, webdev, hr)
tests/test_core.py    14 automated tests
test_connection.py    checks your IBM credentials before you run the app
style.css, index.html UI styling and project landing page
.env.example          environment template (copy to .env)
```

## Setup
```bash
git clone https://github.com/<your-username>/TechPrep-AI-Interview-Trainer.git
cd TechPrep-AI-Interview-Trainer
python -m venv venv && source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env                                  # then fill in your IBM values
python test_connection.py                             # must print SUCCESS
streamlit run app.py
```
Without credentials the app still runs in **offline demo mode** (keyword scoring), so you can test it immediately.

### IBM watsonx.ai values
1. IBM Cloud → Manage → Access (IAM) → API keys → create key → `IBM_CLOUD_API_KEY`.
2. watsonx.ai → your project → Manage → General → **Project ID** → `WATSONX_PROJECT_ID`.
3. Use the region URL where your project lives in `WATSONX_URL`.
4. In Prompt Lab pick a Granite model and put its ID in `WATSONX_MODEL_ID`.

## WhatsApp bot (Twilio Sandbox)
```bash
python whatsapp_bot.py            # port 5000
ngrok http 5000                   # copy the https URL
```
Twilio Console → Messaging → Try it out → Send a WhatsApp message → Sandbox settings →
*When a message comes in* = `https://<ngrok-id>.ngrok-free.app/whatsapp` (POST).
Join the sandbox from your phone, send **hi**, and follow the menu. For production set `TWILIO_VALIDATE=true`.

## Deploy on Streamlit Community Cloud
Push to a **public** GitHub repo → share.streamlit.io → New app → `app.py` → Advanced settings → Secrets:
```toml
IBM_CLOUD_API_KEY = "..."
WATSONX_PROJECT_ID = "..."
WATSONX_URL = "https://us-south.ml.cloud.ibm.com"
WATSONX_MODEL_ID = "ibm/granite-3-8b-instruct"
```

## Tests
```bash
python -m pytest -q tests
```

## Responsible AI
Answers are graded against a curated knowledge base with citations; ungrounded answers cannot be over-scored; the
grading prompt treats the candidate's answer strictly as data. This is practice feedback, not a hiring decision.

## Future scope
Voice-to-text mock interviews, resume PDF parsing, a larger knowledge base ingested from company-specific question sets,
and a vector store (watsonx.ai embeddings) in place of BM25.
