import re

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from config import CORS_ALLOWED_ORIGIN
from error_handlers import register_error_handlers
from infrastructure.database import check_database_connection
from models import user  # noqa: F401 -- registers the User model with Base.metadata
from routes.auth import router as auth_router
from routes.health import router as health_router
from routes.summarize import router as summarize_router

app = FastAPI(title="Backend API")
register_error_handlers(app)
app.include_router(auth_router)
app.include_router(health_router)
app.include_router(summarize_router)
configured_origins = [
    origin.strip()
    for origin in CORS_ALLOWED_ORIGIN.split(",")
    if origin.strip()
]
allow_all_origins = "*" in configured_origins
exact_origins = ["*"] if allow_all_origins else [
    origin for origin in configured_origins if "*" not in origin
]
origin_patterns = [
    re.escape(origin).replace(r"\*", r"\d+")
    for origin in configured_origins
    if "*" in origin and not allow_all_origins
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=exact_origins,
    allow_origin_regex=(
        rf"^(?:{'|'.join(origin_patterns)})$" if origin_patterns else None
    ),
    allow_credentials=not allow_all_origins,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def startup() -> None:
    check_database_connection()


@app.get("/")
def read_root() -> dict[str, str]:
    return {"message": "API is running"}
