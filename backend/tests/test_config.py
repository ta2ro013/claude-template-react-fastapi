import pytest

from app.core.config import Settings


def test_cors_origins_accept_json_and_commas(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("APP_CORS_ORIGINS", '["http://a.test", "http://b.test"]')
    assert Settings().cors_origins == ["http://a.test", "http://b.test"]

    monkeypatch.setenv("APP_CORS_ORIGINS", "http://a.test, http://b.test")
    assert Settings().cors_origins == ["http://a.test", "http://b.test"]


def test_defaults(monkeypatch: pytest.MonkeyPatch) -> None:
    for key in ("APP_NAME", "APP_ENVIRONMENT", "APP_CORS_ORIGINS", "APP_LOG_LEVEL"):
        monkeypatch.delenv(key, raising=False)
    settings = Settings(_env_file=None)
    assert settings.name == "demo-api"
    assert settings.environment == "local"
    assert settings.cors_origins == ["http://localhost:5173"]
