# TriageDesk

AI-assisted helpdesk and automated QA bot.

## Project layout

- `api/` — FastAPI backend service
- `ml/` — ML classification service (planned)
- `frontend/` — React + TypeScript web UI (planned)
- `qa/` — Automated API and Playwright UI test suite (planned)

## Environment variables

Copy `.env.example` to `.env` and replace `your_password_here` with a local password before running Docker Compose:

- `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_DB` — Postgres container credentials
- `DATABASE_URL` — application database connection string (`postgresql+psycopg://...`)
- `TEST_DATABASE_URL` — isolated test database used by `pytest`

## Setup and usage

Start Postgres, run migrations, and launch the API:

```bash
docker compose up -d --build
docker compose run --rm api alembic upgrade head
```

Verify liveness at `http://localhost:8000/health` and DB readiness at `http://localhost:8000/health/db`.

## Tests and linting

Run Ruff and pytest inside the `api` container:

```bash
docker compose run --rm api ruff check .
docker compose run --rm api ruff format --check .
docker compose run --rm api pytest
```
