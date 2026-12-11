from sqlalchemy import select
from sqlalchemy.orm import Session

from models.user import User


def get_existing_token(db: Session, token: str) -> str | None:
    """Return a stored token when a matching user exists."""
    return db.scalar(select(User.token).where(User.token == token))


def create_user_with_token(db: Session, token: str) -> str:
    """Persist and return a user token."""
    user = User(token=token)
    db.add(user)
    db.commit()
    return token
