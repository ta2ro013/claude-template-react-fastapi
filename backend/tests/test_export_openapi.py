import json
from pathlib import Path

import pytest

from app.core.config import Settings
from scripts.export_openapi import export_openapi


def test_export_openapi_writes_public_paths(tmp_path: Path) -> None:
    # --------
    # Arrange
    # --------
    destination = tmp_path / "openapi.json"

    # --------
    # Act
    # --------
    export_openapi(destination)

    # --------
    # Assert
    # --------
    schema = json.loads(destination.read_text(encoding="utf-8"))
    assert "/api/health" in schema["paths"]
    assert "/api/notes" in schema["paths"]
    assert "/api/notes/{note_id}" in schema["paths"]


def test_export_openapi_title_ignores_app_name(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # --------
    # Arrange
    # --------
    monkeypatch.setenv("APP_NAME", "from-env")
    destination = tmp_path / "openapi.json"
    expected = Settings.model_fields["name"].default

    # --------
    # Act
    # --------
    export_openapi(destination)

    # --------
    # Assert
    # --------
    schema = json.loads(destination.read_text(encoding="utf-8"))
    assert schema["info"]["title"] == expected
