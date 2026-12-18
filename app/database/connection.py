from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

from app.config import DATABASE_URL

# check_same_thread=False is needed for SQLite when FastAPI uses threads
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine, autoflush=False)
Base = declarative_base()


def init_db():
    """Create the tables if they don't exist yet."""
    from app.database import models  # noqa: F401  (makes the table known)

    Base.metadata.create_all(bind=engine)