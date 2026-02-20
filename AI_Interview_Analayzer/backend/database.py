import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# default to a SQLite connection; replace with MySQL credentials if needed
# you can override via DATABASE_URL env var if desired
# e.g. export DATABASE_URL="mysql+pymysql://user:password@localhost/interview_ai"
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "sqlite:///./interview_ai.db"
)

# when using sqlite we need the check_same_thread flag; other drivers ignore it
engine_kwargs = {}
if DATABASE_URL.startswith("sqlite"):
    engine_kwargs["connect_args"] = {"check_same_thread": False}

engine = create_engine(DATABASE_URL, **engine_kwargs)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()
