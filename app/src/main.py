import logging
from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.schemas.chat import AskRequest, AskResponse
from app.chat.chat import ask
from app.db.chroma import load_resources


@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Starting application...")
    load_resources()
    print("Resources loaded!")
    yield
    print("Shutting down application...")


app = FastAPI(lifespan=lifespan)


@app.get("/")
def home():
    return {"Author": "Wasi"}


@app.post("/ask", response_model=AskResponse)
def ask_question(question_asked: AskRequest):
    return ask(question=question_asked.question)
