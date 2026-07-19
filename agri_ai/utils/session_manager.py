"""
Session Manager + SQLite Database Handler
"""

import streamlit as st
import sqlite3
import json
import uuid
import os
from datetime import datetime
from pathlib import Path

DB_PATH = Path(__file__).parent.parent / "data" / "agri_ai.db"

# ── DB Init ──────────────────────────────────────────────────────────────────
def get_db():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(DB_PATH), check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    conn.executescript("""
        CREATE TABLE IF NOT EXISTS queries (
            id           INTEGER PRIMARY KEY AUTOINCREMENT,
            session_id   TEXT NOT NULL,
            query_text   TEXT NOT NULL,
            language     TEXT NOT NULL DEFAULT 'English',
            category     TEXT NOT NULL DEFAULT 'General Query',
            confidence   REAL DEFAULT 0,
            response     TEXT,
            model        TEXT DEFAULT 'phi3',
            latency_ms   INTEGER DEFAULT 0,
            tokens       INTEGER DEFAULT 0,
            urgency      TEXT DEFAULT 'normal',
            entities     TEXT DEFAULT '{}',
            is_fallback  INTEGER DEFAULT 0,
            created_at   TEXT DEFAULT (datetime('now'))
        );

        CREATE TABLE IF NOT EXISTS sessions (
            id           TEXT PRIMARY KEY,
            created_at   TEXT DEFAULT (datetime('now')),
            last_active  TEXT DEFAULT (datetime('now')),
            query_count  INTEGER DEFAULT 0
        );

        CREATE TABLE IF NOT EXISTS feedback (
            id           INTEGER PRIMARY KEY AUTOINCREMENT,
            query_id     INTEGER REFERENCES queries(id),
            rating       INTEGER,
            comment      TEXT,
            created_at   TEXT DEFAULT (datetime('now'))
        );

        CREATE INDEX IF NOT EXISTS idx_q_session  ON queries(session_id);
        CREATE INDEX IF NOT EXISTS idx_q_cat      ON queries(category);
        CREATE INDEX IF NOT EXISTS idx_q_lang     ON queries(language);
        CREATE INDEX IF NOT EXISTS idx_q_date     ON queries(created_at);
    """)
    conn.commit()
    conn.close()

# ── Session Init ─────────────────────────────────────────────────────────────
def init_session():
    init_db()
    if "session_id" not in st.session_state:
        st.session_state.session_id = str(uuid.uuid4())[:8]

    defaults = {
        "messages": [],
        "query_count": 0,
        "used_languages": set(),
        "used_categories": set(),
        "avg_confidence": 0.0,
        "total_confidence": 0.0,
        "selected_language": "English",
        "ollama_model": "phi3",
        "temperature": 0.7,
        "max_tokens": 600,
        "stream_mode": True,
        "show_confidence": True,
        "show_entities": False,
        "auto_detect_lang": True,
        "theme": "light",
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

# ── Save Query to DB ──────────────────────────────────────────────────────────
def save_query(
    query_text: str,
    language: str,
    category: str,
    confidence: float,
    response: str,
    model: str = "phi3",
    latency_ms: int = 0,
    tokens: int = 0,
    urgency: str = "normal",
    entities: dict = None,
    is_fallback: bool = False,
) -> int:
    conn = get_db()
    cur = conn.execute("""
        INSERT INTO queries
          (session_id, query_text, language, category, confidence,
           response, model, latency_ms, tokens, urgency, entities, is_fallback)
        VALUES (?,?,?,?,?,?,?,?,?,?,?,?)
    """, (
        st.session_state.get("session_id", "unknown"),
        query_text, language, category, confidence,
        response, model, latency_ms, tokens, urgency,
        json.dumps(entities or {}), int(is_fallback)
    ))
    conn.execute("""
        INSERT INTO sessions (id) VALUES (?)
        ON CONFLICT(id) DO UPDATE SET
          last_active = datetime('now'),
          query_count = query_count + 1
    """, (st.session_state.get("session_id", "unknown"),))
    conn.commit()
    qid = cur.lastrowid
    conn.close()
    return qid

# ── Fetch Query History ───────────────────────────────────────────────────────
def get_history(
    limit: int = 50,
    category_filter: str = None,
    language_filter: str = None,
    search_text: str = None,
) -> list:
    conn = get_db()
    sql = "SELECT * FROM queries WHERE 1=1"
    params = []
    if category_filter and category_filter != "All":
        sql += " AND category = ?"; params.append(category_filter)
    if language_filter and language_filter != "All":
        sql += " AND language = ?"; params.append(language_filter)
    if search_text:
        sql += " AND query_text LIKE ?"; params.append(f"%{search_text}%")
    sql += " ORDER BY created_at DESC LIMIT ?"
    params.append(limit)
    rows = [dict(r) for r in conn.execute(sql, params).fetchall()]
    conn.close()
    return rows

# ── Analytics ─────────────────────────────────────────────────────────────────
def get_analytics() -> dict:
    conn = get_db()

    total = conn.execute("SELECT COUNT(*) FROM queries").fetchone()[0]
    by_cat = dict(conn.execute(
        "SELECT category, COUNT(*) FROM queries GROUP BY category ORDER BY COUNT(*) DESC"
    ).fetchall())
    by_lang = dict(conn.execute(
        "SELECT language, COUNT(*) FROM queries GROUP BY language ORDER BY COUNT(*) DESC"
    ).fetchall())
    avg_conf = conn.execute("SELECT AVG(confidence) FROM queries").fetchone()[0] or 0
    avg_latency = conn.execute("SELECT AVG(latency_ms) FROM queries WHERE latency_ms > 0").fetchone()[0] or 0
    fallback_count = conn.execute("SELECT COUNT(*) FROM queries WHERE is_fallback=1").fetchone()[0]
    by_day = dict(conn.execute(
        "SELECT date(created_at), COUNT(*) FROM queries GROUP BY date(created_at) ORDER BY date(created_at) DESC LIMIT 7"
    ).fetchall())
    urgency = dict(conn.execute(
        "SELECT urgency, COUNT(*) FROM queries GROUP BY urgency"
    ).fetchall())
    conn.close()

    return {
        "total": total,
        "by_category": by_cat,
        "by_language": by_lang,
        "avg_confidence": avg_conf,
        "avg_latency": avg_latency,
        "fallback_count": fallback_count,
        "by_day": by_day,
        "urgency": urgency,
    }

# ── Delete History ─────────────────────────────────────────────────────────────
def clear_history():
    conn = get_db()
    conn.execute("DELETE FROM queries")
    conn.commit()
    conn.close()

# ── Save Feedback ─────────────────────────────────────────────────────────────
def save_feedback(query_id: int, rating: int, comment: str = ""):
    conn = get_db()
    conn.execute(
        "INSERT INTO feedback (query_id, rating, comment) VALUES (?,?,?)",
        (query_id, rating, comment)
    )
    conn.commit()
    conn.close()

# ── Update Session Stats ───────────────────────────────────────────────────────
def update_session_stats(language: str, category: str, confidence: float):
    st.session_state.query_count += 1
    st.session_state.used_languages.add(language)
    st.session_state.used_categories.add(category)
    st.session_state.total_confidence += confidence
    st.session_state.avg_confidence = (
        st.session_state.total_confidence / st.session_state.query_count
    )
