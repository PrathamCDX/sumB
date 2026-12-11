"""SQLAlchemy connection and session setup for the local SQLite database."""

from collections.abc import Generator

from sqlalchemy import create_engine, text
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from config import DATABASE_URL

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {},
)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)


class Base(DeclarativeBase):
    """Base class for SQLAlchemy ORM models."""


def get_db() -> Generator[Session, None, None]:
    """Yield a database session and always close it after the request."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def initialize_database() -> None:
    """Create tables registered on Base (for example, imported model modules)."""
    Base.metadata.create_all(bind=engine)


def check_database_connection() -> None:
    """Verify the database is reachable; let failures abort application startup."""
    with SessionLocal() as session:
        session.execute(text("SELECT 1"))
