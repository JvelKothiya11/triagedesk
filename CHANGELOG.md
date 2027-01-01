# Changelog

All notable changes to this project will be documented in this file.

## [Unreleased]

### Added

- Monorepo layout (`api/`, `ml/`, `frontend/`, `qa/`) with `.gitignore` and MIT `LICENSE`.
- FastAPI `/health` endpoint with `pytest` test (`TestClient` and `httpx2`).
- Docker and Docker Compose setup for `api/` using Python 3.12 and `uv`.
- GitHub Actions CI running Ruff lint/format checks, `pytest`, and Gitleaks secret scanning.
- PostgreSQL 19 service in `docker-compose.yml` with persistent volume and healthcheck, plus `.env.example`.
- Pydantic settings (`app/config.py`), SQLAlchemy session dependency (`app/db.py`), and `GET /health/db`.
- `User`, `Ticket`, and `Comment` ORM models (`app/models.py`) and initial Alembic migration.
- Isolated `triagedesk_test` database harness (`tests/conftest.py`), model/DB-health tests, and Postgres CI job.
