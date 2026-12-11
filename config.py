"""Load environment variables once and expose application configuration."""

import os

from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./app.db")
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
OPENROUTER_MODEL = os.getenv("OPENROUTER_MODEL")
OPENROUTER_API_URL = os.getenv(
    "OPENROUTER_API_URL",
    "https://openrouter.ai/api/v1/chat/completions",
)
CORS_ALLOWED_ORIGIN = os.getenv(
    "CORS_ALLOWED_ORIGIN",
    "http://localhost,https://localhost,http://localhost:*,https://localhost:*,"
    "http://127.0.0.1,https://127.0.0.1,http://127.0.0.1:*,https://127.0.0.1:*,"
    "http://[::1],https://[::1],http://[::1]:*,https://[::1]:*",
)

__all__ = [
    "DATABASE_URL",
    "CORS_ALLOWED_ORIGIN",
    "OPENROUTER_API_KEY",
    "OPENROUTER_API_URL",
    "OPENROUTER_MODEL",
]
