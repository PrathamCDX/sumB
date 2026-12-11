# Briefly backend API

FastAPI service for health checks, authentication, and webpage summarization. It uses SQLite by default and OpenRouter to generate summaries.

## Requirements

- Python 3.14 or a compatible Python version
- An OpenRouter API key and model ID for the summarize endpoint

## Get an OpenRouter API key

1. Sign in to [OpenRouter](https://openrouter.ai/).
2. Open [API Keys](https://openrouter.ai/settings/keys) in your account settings.
3. Create a key and copy it when it is shown.
4. Paste it into `OPENROUTER_API_KEY` in `backend/.env` after completing setup below. Keep the key private and do not commit `.env` to source control.

Choose a model ID supported by OpenRouter and set it as `OPENROUTER_MODEL` in the same `.env` file.

## Set up

From the repository root, open a terminal and run:

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
```

On Windows PowerShell, use `.venv/Scripts/Activate.ps1` after changing into `backend`.

Edit `.env` and set `OPENROUTER_API_KEY` and `OPENROUTER_MODEL`. `CORS_ALLOWED_ORIGIN=*` allows requests from all origins. To limit access, replace it with a comma-separated list of allowed origins; a `*` in a port position matches numeric ports, such as `http://localhost:*`.

## Initialize the database

With the virtual environment activated and from the `backend` directory, apply migrations:

```bash
alembic upgrade head
```

SQLite is used by default at `./app.db`. Set `DATABASE_URL` in `.env` to use another database URL. The app checks database connectivity during startup and will fail to start if the database is unavailable.

## Start the server

From the `backend` directory, with the virtual environment activated:

```bash
uvicorn main:app --reload
```

The API is available at [http://localhost:8000](http://localhost:8000), and interactive API documentation is at [http://localhost:8000/docs](http://localhost:8000/docs). Leave this terminal running. In another terminal, start the frontend by following [`../frontend/README.md`](../frontend/README.md).

## Endpoints

- `GET /health` — service health check used by the frontend during startup.
- `POST /api/auth` — reuses a valid bearer token or creates a user and returns a new token.
- `POST /api/summarize` — fetches and summarizes a webpage using OpenRouter. Send JSON such as:

  ```json
  {
    "webUrl": "https://example.com"
  }
  ```

Responses use the envelope `{ "success": bool, "message": string, "statusCode": int, "data": object }`.
