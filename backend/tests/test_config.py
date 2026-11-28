import pytest
from pydantic_settings import SettingsConfigDict

from app.core.config import Environment, Settings


class EnvOnlySettings(Settings):
    """Settings that ignore dotenv files so defaults can be tested in isolation."""

    model_config = SettingsConfigDict(env_prefix="APP_", env_file=None, extra="ignore")


def test_cors_origins_accept_json(monkeypatch: pytest.MonkeyPatch) -> None:
    # --------
    # Arrange
    # --------
    monkeypatch.setenv("APP_CORS_ORIGINS", '["http://a.test", "http://b.test"]')

    # --------
    # Act
    # --------
    settings = Settings()

    # --------
    # Assert
    # --------
    assert settings.cors_origins == ["http://a.test", "http://b.test"]


def test_cors_origins_accept_commas(monkeypatch: pytest.MonkeyPatch) -> None:
    # --------
    # Arrange
    # --------
    monkeypatch.setenv("APP_CORS_ORIGINS", "http://a.test, http://b.test")

    # --------
    # Act
    # --------
    settings = Settings()

    # --------
    # Assert
    # --------
    assert settings.cors_origins == ["http://a.test", "http://b.test"]


def test_defaults(monkeypatch: pytest.MonkeyPatch) -> None:
    # --------
    # Arrange
    # --------
    for key in ("APP_NAME", "APP_ENVIRONMENT", "APP_CORS_ORIGINS", "APP_LOG_LEVEL"):
        monkeypatch.delenv(key, raising=False)

    # --------
    # Act
    # --------
    settings = EnvOnlySettings()

    # --------
    # Assert
    # --------
    assert settings.name == "demo-api"
    assert settings.environment is Environment.LOCAL
    assert settings.cors_origins == ["http://localhost:5173"]
