# Changelog

All notable changes to this project will be documented in this file.

## [Unreleased]

### Added

- Monorepo layout (`api/`, `ml/`, `frontend/`, `qa/`) with `.gitignore` and MIT `LICENSE`.
- FastAPI `/health` endpoint with `pytest` test (`TestClient` and `httpx2`).
- Docker and Docker Compose setup for `api/` using Python 3.12 and `uv`.
- GitHub Actions CI running Ruff lint/format checks, `pytest`, and Gitleaks secret scanning.
