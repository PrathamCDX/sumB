import secrets


from infrastructure.database import SessionLocal
from respositories.user_repository import create_user_with_token, get_existing_token


def _bearer_token(authorization: str | None) -> str | None:
    if authorization is None:
        return None

    scheme, separator, token = authorization.partition(" ")
    if not separator or scheme.lower() != "bearer" or not token.strip():
        return None
    return token.strip()


def authenticate_or_create_user(authorization: str | None) -> str:
    """Reuse a known bearer token or create a user with a new random token."""
    bearer_token = _bearer_token(authorization)
    with SessionLocal() as db:
        if bearer_token is not None:
            existing_token = get_existing_token(db, bearer_token)
            if existing_token is not None:
                return existing_token

        token = secrets.token_urlsafe(32)
        return create_user_with_token(db, token)
