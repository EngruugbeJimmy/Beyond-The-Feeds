"""Centralized, typed application settings."""

from __future__ import annotations

import os
from functools import lru_cache
from pathlib import Path
from typing import Literal

from pydantic import Field, SecretStr, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

Environment = Literal["local", "test", "staging", "production"]
LogLevel = Literal["CRITICAL", "ERROR", "WARNING", "INFO", "DEBUG"]

ROOT_ENV_FILE = Path(__file__).resolve().parents[4] / ".env"


class Settings(BaseSettings):
    """Validated configuration shared by the API process and its modules."""

    model_config = SettingsConfigDict(
        env_prefix="BTF_",
        env_file=None,
        env_file_encoding="utf-8",
        extra="ignore",
        hide_input_in_errors=True,
        case_sensitive=False,
    )

    environment: Environment = "local"
    app_name: str = Field(default="Beyond the Feeds", min_length=1)
    app_version: str = Field(default="0.1.0", min_length=1)
    log_level: LogLevel = "INFO"

    api_host: str = Field(default="127.0.0.1", min_length=1)
    api_port: int = Field(default=8000, ge=1, le=65535)

    database_host: str = Field(default="localhost", min_length=1)
    database_port: int = Field(default=5432, ge=1, le=65535)
    database_name: str = Field(default="beyond_the_feeds", min_length=1)
    database_user: str = Field(default="btf_app", min_length=1)
    database_password: SecretStr | None = None

    redis_host: str = Field(default="localhost", min_length=1)
    redis_port: int = Field(default=6379, ge=1, le=65535)

    @model_validator(mode="after")
    def require_database_password_outside_local_development(self) -> Settings:
        if self.environment in ("staging", "production") and (
            self.database_password is None
            or not self.database_password.get_secret_value().strip()
        ):
            raise ValueError(
                "BTF_DATABASE_PASSWORD is required in staging and production"
            )
        return self


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Return process settings, loading the repository .env only in local mode."""

    selected_environment = os.environ.get("BTF_ENVIRONMENT", "local").strip().lower()
    local_env_file = ROOT_ENV_FILE if selected_environment == "local" else None
    return Settings(environment=selected_environment, _env_file=local_env_file)
