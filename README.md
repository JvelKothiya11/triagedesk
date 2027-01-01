# TriageDesk

AI-assisted helpdesk and automated QA bot.

## Project layout

- `api/` — FastAPI backend service
- `ml/` — ML classification service (planned)
- `frontend/` — React + TypeScript web UI (planned)
- `qa/` — Automated API and Playwright UI test suite (planned)

## Setup and usage

Build and start the API container with Docker Compose:

```bash
docker compose up --build
```

Check the API health endpoint at `http://localhost:8000/health` (returns `{"status": "ok"}`).

## Environment variables

No environment variables are required yet.

## Tests and linting

Run Ruff and pytest inside the `api` container:

```bash
docker compose run --rm api ruff check .
docker compose run --rm api ruff format --check .
docker compose run --rm api pytest
```
