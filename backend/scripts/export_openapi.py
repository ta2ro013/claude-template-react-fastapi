"""Write FastAPI's OpenAPI schema to a JSON file. Does not start a server."""

import json
import sys
from pathlib import Path

from pydantic_settings import BaseSettings, PydanticBaseSettingsSource, SettingsConfigDict

from app.core.config import Environment, Settings
from app.main import create_app


class ExportSettings(Settings):
    """Init values only, so `APP_*` and `backend/.env` cannot change the schema."""

    model_config = SettingsConfigDict(env_prefix="APP_", env_file=None, extra="ignore")

    @classmethod
    def settings_customise_sources(
        cls,
        settings_cls: type[BaseSettings],
        init_settings: PydanticBaseSettingsSource,
        env_settings: PydanticBaseSettingsSource,
        dotenv_settings: PydanticBaseSettingsSource,
        file_secret_settings: PydanticBaseSettingsSource,
    ) -> tuple[PydanticBaseSettingsSource, ...]:
        del settings_cls, env_settings, dotenv_settings, file_secret_settings
        return (init_settings,)


def settings_from_defaults() -> Settings:
    return ExportSettings(
        name="demo-api",
        environment=Environment.LOCAL,
        cors_origins=["http://localhost:5173"],
        log_level="INFO",
    )


def export_openapi(destination: Path) -> None:
    schema = create_app(settings_from_defaults()).openapi()
    destination.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(schema, ensure_ascii=False, indent=2, sort_keys=True)
    destination.write_text(f"{text}\n", encoding="utf-8")


def main(argv: list[str] | None = None) -> None:
    args = sys.argv[1:] if argv is None else argv
    if len(args) != 1:
        print("usage: python -m scripts.export_openapi <output.json>", file=sys.stderr)
        raise SystemExit(2)
    export_openapi(Path(args[0]))


if __name__ == "__main__":
    main()
