# Backend API

FastAPI backend with SQLite persistence, Alembic migrations, and webpage summarization through OpenRouter.

## Requirements

- Python 3.14 or a compatible Python version
- An OpenRouter API key and model ID to use the summarize endpoint

## Setup

Run these commands from the backend directory:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Copy `.env.example` to `.env`, then set `OPENROUTER_API_KEY` and `OPENROUTER_MODEL` in `.env`. The other settings have local defaults. `CORS_ALLOWED_ORIGIN` accepts a comma-separated list of origins; `*` can stand for a numeric port, such as `http://localhost:*`.

## Database

Apply database migrations before starting the server:

```bash
alembic upgrade head
```

SQLite is used by default at `./app.db`. Set `DATABASE_URL` in `.env` to use a different database URL. The app checks database connectivity during startup and fails to start if the database is unavailable.

## Run

```bash
uvicorn main:app --reload
```

The API is available at `http://127.0.0.1:8000`. Interactive API documentation is at `http://127.0.0.1:8000/docs`.

## Endpoints

- `GET /health` — service health check.
- `POST /api/auth` — reuses a valid bearer token or creates a user and returns a new token.
- `POST /api/summarize` — fetches and summarizes a webpage using OpenRouter. Send JSON such as:

  ```json
  {
    "webUrl": "https://example.com"
  }
  ```

Responses use the envelope `{ "success": bool, "message": string, "statusCode": int, "data": object }`.
