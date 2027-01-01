from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Requires DATABASE_URL at import time; ignores unrelated env vars."""

    database_url: str
    test_database_url: str | None = None

    model_config = SettingsConfigDict(extra="ignore")


settings = Settings()
