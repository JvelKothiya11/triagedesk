from collections.abc import Generator

import pytest
from alembic.config import Config
from fastapi.testclient import TestClient
from sqlalchemy import Engine, create_engine, text
from sqlalchemy.engine import make_url
from sqlalchemy.orm import Session

from alembic import command
from app.config import settings
from app.db import get_db
from app.main import app


def _get_test_url() -> str:
    """Reject missing or dev-matching URLs so tests never touch dev data."""
    if not settings.test_database_url:
        raise RuntimeError("TEST_DATABASE_URL must be set to run tests.")
    if settings.test_database_url == settings.database_url:
        raise RuntimeError("TEST_DATABASE_URL must differ from DATABASE_URL.")
    return settings.test_database_url


def _ensure_test_database(test_url: str) -> None:
    """Create the test database if missing; CREATE DATABSE requires AUTOCOMMIT."""
    url = make_url(test_url)
    db_name = url.database
    if not db_name or not db_name.replace("_", "").isalnum():
        raise ValueError(f"Invalid test database name: {db_name!r}")
    admin_engine = create_engine(
        url.set(database="postgres"), isolation_level="AUTOCOMMIT"
    )
    try:
        with admin_engine.connect() as conn:
            exists = conn.execute(
                text("SELECT 1 FROM pg_database WHERE datname = :name"),
                {"name": db_name},
            ).scalar()
            if not exists:
                conn.execute(text(f'CREATE DATABASE "{db_name}"'))
    finally:
        admin_engine.dispose()


@pytest.fixture(scope="session")
def test_engine() -> Generator[Engine, None, None]:
    """Ensure the test DB exists and is migrated to head once per session."""
    test_url = _get_test_url()
    _ensure_test_database(test_url)
    alembic_cfg = Config("alembic.ini")
    alembic_cfg.set_main_option("sqlalchemy.url", test_url.replace("%", "%%"))
    command.upgrade(alembic_cfg, "head")
    engine = create_engine(test_url, pool_pre_ping=True)
    try:
        yield engine
    finally:
        engine.dispose()


@pytest.fixture
def db_session(test_engine: Engine) -> Generator[Session, None, None]:
    """Isolate each test in a transaction that rolls back on teardown."""
    connection = test_engine.connect()
    transaction = connection.begin()
    session = Session(
        bind=connection,
        expire_on_commit=False,
        join_transaction_mode="create_savepoint",
    )
    try:
        yield session
    finally:
        session.close()
        transaction.rollback()
        connection.close()


@pytest.fixture
def client(db_session: Session) -> Generator[TestClient, None, None]:
    """Override FastAPI's get_db so HTTP tests use the isolated test session."""

    def _override_get_db() -> Generator[Session, None, None]:
        yield db_session

    app.dependency_overrides[get_db] = _override_get_db
    try:
        yield TestClient(app)
    finally:
        app.dependency_overrides.clear()
