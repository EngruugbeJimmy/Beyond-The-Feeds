from __future__ import annotations

from collections.abc import Iterator
from pathlib import Path

import pytest
from pydantic import SecretStr, ValidationError

from beyond_the_feeds import config
from beyond_the_feeds.config import Settings, get_settings

ENVIRONMENT_VARIABLES = (
    "BTF_ENVIRONMENT",
    "BTF_APP_NAME",
    "BTF_APP_VERSION",
    "BTF_LOG_LEVEL",
    "BTF_API_HOST",
    "BTF_API_PORT",
    "BTF_DATABASE_HOST",
    "BTF_DATABASE_PORT",
    "BTF_DATABASE_NAME",
    "BTF_DATABASE_USER",
    "BTF_DATABASE_PASSWORD",
    "BTF_REDIS_HOST",
    "BTF_REDIS_PORT",
)


@pytest.fixture(autouse=True)
def isolated_environment(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> Iterator[None]:
    for variable in ENVIRONMENT_VARIABLES:
        monkeypatch.delenv(variable, raising=False)
    monkeypatch.setattr(config, "ROOT_ENV_FILE", tmp_path / "absent.env")
    get_settings.cache_clear()
    try:
        yield
    finally:
        get_settings.cache_clear()


def test_valid_settings_construction() -> None:
    settings = Settings(
        environment="test",
        api_port="8080",
        database_password="local-test-secret",
        _env_file=None,
    )

    assert settings.environment == "test"
    assert settings.api_port == 8080
    assert isinstance(settings.database_password, SecretStr)


def test_expected_local_defaults() -> None:
    settings = Settings(_env_file=None)

    assert settings.environment == "local"
    assert settings.app_name == "Beyond the Feeds"
    assert settings.app_version == "0.1.0"
    assert settings.log_level == "INFO"
    assert settings.api_host == "127.0.0.1"
    assert settings.api_port == 8000
    assert settings.database_host == "localhost"
    assert settings.database_port == 5432
    assert settings.database_name == "beyond_the_feeds"
    assert settings.database_user == "btf_app"
    assert settings.database_password is None
    assert settings.redis_host == "localhost"
    assert settings.redis_port == 6379


@pytest.mark.parametrize("environment", ["local", "test", "staging", "production"])
def test_supported_environments(environment: str) -> None:
    values = {"environment": environment, "_env_file": None}
    if environment in ("staging", "production"):
        values["database_password"] = "isolated-test-secret"

    assert Settings(**values).environment == environment


def test_invalid_environment_is_rejected() -> None:
    with pytest.raises(ValidationError, match="environment"):
        Settings(environment="development", _env_file=None)


@pytest.mark.parametrize("field", ["api_port", "database_port", "redis_port"])
@pytest.mark.parametrize("port", [0, 65536, "not-a-port"])
def test_invalid_ports_are_rejected(field: str, port: object) -> None:
    with pytest.raises(ValidationError):
        Settings(**{field: port, "_env_file": None})


def test_invalid_logging_level_is_rejected() -> None:
    with pytest.raises(ValidationError, match="log_level"):
        Settings(log_level="TRACE", _env_file=None)


@pytest.mark.parametrize("environment", ["staging", "production"])
def test_nonlocal_environment_requires_database_password(environment: str) -> None:
    with pytest.raises(ValidationError) as error:
        Settings(environment=environment, _env_file=None)

    assert "BTF_DATABASE_PASSWORD is required" in str(error.value)


def test_secret_is_redacted_from_repr_and_validation_errors() -> None:
    secret = "never-print-this-secret"
    settings = Settings(database_password=secret, _env_file=None)

    assert secret not in repr(settings)
    assert "**********" in repr(settings)

    with pytest.raises(ValidationError) as error:
        Settings(
            database_password=secret,
            api_port="invalid",
            _env_file=None,
        )
    assert secret not in str(error.value)


def test_get_settings_returns_cached_instance(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("BTF_APP_NAME", "First Name")
    first = get_settings()
    monkeypatch.setenv("BTF_APP_NAME", "Second Name")

    assert get_settings() is first
    assert get_settings().app_name == "First Name"


def test_local_dotenv_path_is_repository_root_and_loads_values(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    expected_root = Path(__file__).resolve().parents[4]
    assert Path(config.__file__).resolve().parents[4] == expected_root
    assert (expected_root / ".env").is_absolute()

    dotenv_path = tmp_path / ".env"
    dotenv_path.write_text(
        "BTF_ENVIRONMENT=production\nBTF_DATABASE_HOST=dotenv-db\n",
        encoding="utf-8",
    )
    monkeypatch.setattr(config, "ROOT_ENV_FILE", dotenv_path)
    monkeypatch.chdir(tmp_path.parent)

    settings = get_settings()

    assert config.ROOT_ENV_FILE == dotenv_path
    assert settings.environment == "local"
    assert settings.database_host == "dotenv-db"


def test_process_environment_takes_precedence_over_local_dotenv(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    dotenv_path = tmp_path / ".env"
    dotenv_path.write_text("BTF_DATABASE_HOST=dotenv-db\n", encoding="utf-8")
    monkeypatch.setattr(config, "ROOT_ENV_FILE", dotenv_path)
    monkeypatch.setenv("BTF_DATABASE_HOST", "process-db")

    assert get_settings().database_host == "process-db"


@pytest.mark.parametrize("environment", ["test", "staging", "production"])
def test_nonlocal_environments_do_not_load_dotenv(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path, environment: str
) -> None:
    dotenv_path = tmp_path / ".env"
    dotenv_path.write_text("BTF_REDIS_HOST=dotenv-redis\n", encoding="utf-8")
    monkeypatch.setattr(config, "ROOT_ENV_FILE", dotenv_path)
    monkeypatch.setenv("BTF_ENVIRONMENT", environment)
    monkeypatch.setenv("BTF_DATABASE_PASSWORD", "isolated-test-secret")

    settings = get_settings()

    assert settings.environment == environment
    assert settings.redis_host == "localhost"


def test_invalid_process_environment_fails_clearly(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("BTF_ENVIRONMENT", "preview")

    with pytest.raises(ValidationError, match="environment"):
        get_settings()


def test_database_and_redis_settings_need_no_live_connections() -> None:
    settings = Settings(
        database_host="db.invalid",
        redis_host="redis.invalid",
        _env_file=None,
    )

    assert settings.database_host == "db.invalid"
    assert settings.redis_host == "redis.invalid"
