from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel
from db import init_db, save_chat, get_history

from agents import run_agent

BASE_DIR = Path(__file__).parent

app = FastAPI()
init_db()


class Question(BaseModel):
    question: str


@app.get("/")
def home():
    return FileResponse(BASE_DIR / "static" / "index.html")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/ask")
def ask(body: Question):
    answer = run_agent(body.question)
    if not answer.startswith("Sorry, the LLM call failed"):
        save_chat(body.question, answer)
    return {"answer": answer}


@app.get("/history")
def history():
    rows = get_history()
    return [
        {"id": r[0], "question": r[1], "answer": r[2], "time": r[3]}
        for r in rows
    ]