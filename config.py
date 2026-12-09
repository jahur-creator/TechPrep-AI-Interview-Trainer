"""Central configuration.

Reads settings from (1) environment variables / .env, then (2) Streamlit
secrets (used on Streamlit Community Cloud). Keys are never hard-coded.
"""
import os
from pathlib import Path

try:  # python-dotenv is optional at runtime
    from dotenv import load_dotenv
    load_dotenv()
except Exception:  # pragma: no cover
    pass

BASE_DIR = Path(__file__).parent
KB_DIR = BASE_DIR / "knowledge_base"

import os

try:
    import streamlit as st
    for _key in ["IBM_CLOUD_API_KEY", "WATSONX_PROJECT_ID", "WATSONX_URL", "WATSONX_MODEL_ID"]:
        if _key in st.secrets and not os.environ.get(_key):
            os.environ[_key] = str(st.secrets[_key])
except Exception:
    pass

def get(key: str, default: str = "") -> str:
    value = os.getenv(key)
    if value:
        return value
    try:  # Streamlit Cloud secrets
        import streamlit as st
        if key in st.secrets:
            return str(st.secrets[key])
    except Exception:
        pass
    return default


WATSONX_URL = lambda: get("WATSONX_URL", "https://us-south.ml.cloud.ibm.com")
WATSONX_API_KEY = lambda: get("IBM_CLOUD_API_KEY")
WATSONX_PROJECT_ID = lambda: get("WATSONX_PROJECT_ID")
# Pick the Granite model that is listed in YOUR watsonx.ai Prompt Lab / region.
WATSONX_MODEL_ID = lambda: get("WATSONX_MODEL_ID", "ibm/granite-4-h-small")
DB_PATH = lambda: get("DB_PATH", str(BASE_DIR / "techprep.db"))

ROLES = {
    "Python Developer": ["python", "dsa"],
    "SQL / Database Developer": ["sql", "python"],
    "Software Engineer (DSA focus)": ["dsa", "python"],
    "Web Developer": ["webdev", "sql"],
    "Full Stack / General Fresher": ["python", "sql", "webdev", "dsa"],
}
TOPIC_LABELS = {
    "python": "Python", "sql": "SQL & Databases", "dsa": "Data Structures & Algorithms",
    "webdev": "Web Development", "hr": "HR & Behavioural",
}
# Words in a pasted resume that hint at a topic.
RESUME_HINTS = {
    "python": ["python", "django", "flask", "pandas", "numpy"],
    "sql": ["sql", "mysql", "postgres", "rdbms", "database", "sqlite", "oracle"],
    "webdev": ["html", "css", "javascript", "react", "web development", "node"],
    "dsa": ["algorithm", "data structure", "leetcode", "dsa", "competitive"],
}
