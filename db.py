import os

import psycopg
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")


def get_connection():
    if not DATABASE_URL:
        raise RuntimeError("DATABASE_URL is not set. Check your .env file.")
    return psycopg.connect(DATABASE_URL, sslmode="require", connect_timeout=10)


def init_db():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS chat_history (
                id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
                question TEXT NOT NULL,
                answer TEXT NOT NULL,
                created_at TIMESTAMPTZ NOT NULL DEFAULT now()
            )
        """)
        conn.execute("ALTER TABLE chat_history ENABLE ROW LEVEL SECURITY")


def save_chat(question, answer):
    with get_connection() as conn:
        conn.execute(
            "INSERT INTO chat_history (question, answer) VALUES (%s, %s)",
            (question, answer)
        )


def get_history(limit=10):
    with get_connection() as conn:
        return conn.execute(
            "SELECT id, question, answer, created_at "
            "FROM chat_history ORDER BY id DESC LIMIT %s",
            (limit,)
        ).fetchall()