from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from app.config.settings import settings

engine = create_engine(settings.DATABASE_URL)
connect_args = {"check_same_thread": False}

SessionLocal = sessionmaker(autoflush=False, autocommit=False, bind=engine)


class Base(DeclarativeBase):
    """every model on this project inherit from this class"""

    pass


def get_db():
    """fast api dependency, yeilds a db session for duration of one req and then closes it"""
    with SessionLocal() as db:
        yield db
