import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "chat.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def init_db():
    conn = get_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS chat_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question TEXT NOT NULL,
            answer TEXT NOT NULL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()


def save_chat(question, answer):
    conn = get_connection()
    conn.execute(
        "INSERT INTO chat_history (question, answer) VALUES (?, ?)",
        (question, answer)
    )
    conn.commit()
    conn.close()


def get_history(limit=10):
    conn = get_connection()
    rows = conn.execute(
        "SELECT id, question, answer, created_at FROM chat_history ORDER BY id DESC LIMIT ?",
        (limit,)
    ).fetchall()
    conn.close()
    return rows