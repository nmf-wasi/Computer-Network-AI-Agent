import logging
from pathlib import Path
from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.schemas.chat import AskRequest, AskResponse
from app.chat.chat import ask
from app.db.chroma import load_resources

LOG_DIR = Path(__file__).resolve().parents[1] / "logging"
LOG_DIR.mkdir(exist_ok=True)

LOG_FILE = LOG_DIR / "app.log"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    handlers=[
        logging.FileHandler(LOG_FILE, encoding="utf-8"),
    ],
    force=True,
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    load_resources()
    yield


app = FastAPI(lifespan=lifespan)


@app.get("/")
def home():
    return {"Author": "Wasi"}


@app.post("/ask", response_model=AskResponse)
def ask_question(question_asked: AskRequest):
    return ask(question=question_asked.question)
