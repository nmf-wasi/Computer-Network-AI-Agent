import os

# set before the app is imported
os.environ["TESTING"] = "TRUE"
os.environ["DATABASE_URL"] = "postgresql+psycopg://u:p@localhost:5432/unused"
os.environ["SECRET_KEY"] = "test-secret-key-at-least-32-characters"
os.environ["ALGORITHM"] = "HS256"
os.environ["TEST_DATABASE_URL"] = "unused"
os.environ["GEMINI_API_KEY"] = "dummy"

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.db.database import Base, get_db
from app.src.main import app


@pytest.fixture
def client():
    engine = create_engine(
        "sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool
    )
    Base.metadata.create_all(engine)
    TestSession = sessionmaker(bind=engine)

    def test_db():
        with TestSession() as db:
            yield db

    app.dependency_overrides[get_db] = test_db
    yield TestClient(app)
    app.dependency_overrides.clear()