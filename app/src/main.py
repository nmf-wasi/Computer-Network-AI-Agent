from contextlib import asynccontextmanager
from fastapi import FastAPI, Depends
from app.middleware.logging import setup_logging
from app.schemas.chat import AskRequest, AskResponse
from app.chat.chat import ask
from app.db.chroma import load_resources
from app.middleware.errors import global_exception_handler
from app.middleware.rate_limitter import rate_limitter
from app.models.users import User
from app.utils.dependency import get_current_user
from app.router import users

setup_logging()


@asynccontextmanager
async def lifespan(app: FastAPI):
    load_resources()
    yield


app = FastAPI(lifespan=lifespan)
app.add_exception_handler(Exception, global_exception_handler)
app.middleware("http")(rate_limitter)


@app.get("/")
def home():
    return {"Author": "Wasi"}


@app.post("/ask", response_model=AskResponse)
def ask_question(
    question_asked: AskRequest, current_user: User = Depends(get_current_user)
):
    return ask(question=question_asked.question)


app.include_router(users.router, prefix="/api/users", tags=["users"])
