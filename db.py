"""SQLite persistence: sessions and per-answer scores (progress tracking)."""
import sqlite3
from datetime import datetime

import config


def _conn():
    con = sqlite3.connect(config.DB_PATH())
    con.row_factory = sqlite3.Row
    return con


def init():
    with _conn() as con:
        con.executescript("""
        CREATE TABLE IF NOT EXISTS sessions(
            id INTEGER PRIMARY KEY AUTOINCREMENT, started_at TEXT, candidate TEXT,
            role TEXT, level TEXT, channel TEXT, avg_score REAL);
        CREATE TABLE IF NOT EXISTS answers(
            id INTEGER PRIMARY KEY AUTOINCREMENT, session_id INTEGER, topic TEXT,
            question_id TEXT, difficulty TEXT, score REAL, coverage REAL,
            FOREIGN KEY(session_id) REFERENCES sessions(id));
        """)


def save_session(candidate, role, level, channel, turns):
    """turns: list of dicts with topic, question_id, difficulty, score, coverage."""
    init()
    avg = round(sum(t["score"] for t in turns) / len(turns), 2) if turns else 0.0
    with _conn() as con:
        cur = con.execute(
            "INSERT INTO sessions(started_at,candidate,role,level,channel,avg_score) VALUES(?,?,?,?,?,?)",
            (datetime.now().isoformat(timespec="seconds"), candidate, role, level, channel, avg))
        sid = cur.lastrowid
        con.executemany(
            "INSERT INTO answers(session_id,topic,question_id,difficulty,score,coverage) VALUES(?,?,?,?,?,?)",
            [(sid, t["topic"], t["question_id"], t["difficulty"], t["score"], t["coverage"]) for t in turns])
    return sid


def history(candidate):
    init()
    with _conn() as con:
        return [dict(r) for r in con.execute(
            "SELECT id, started_at, role, level, channel, avg_score FROM sessions "
            "WHERE candidate=? ORDER BY id", (candidate,))]


def topic_stats(candidate):
    init()
    with _conn() as con:
        return [dict(r) for r in con.execute(
            "SELECT a.topic, ROUND(AVG(a.score),2) AS avg_score, COUNT(*) AS answered "
            "FROM answers a JOIN sessions s ON s.id=a.session_id WHERE s.candidate=? "
            "GROUP BY a.topic ORDER BY avg_score", (candidate,))]
