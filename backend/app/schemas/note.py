from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, field_validator


def _strip_required_title(value: object) -> object:
    if not isinstance(value, str):
        return value
    stripped = value.strip()
    if not stripped:
        raise ValueError("title must not be blank")
    return stripped


def _strip_optional_text(value: object) -> object:
    if not isinstance(value, str):
        return value
    return value.strip()


class NoteCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    body: str = Field(default="", max_length=5000)

    @field_validator("title", mode="before")
    @classmethod
    def title_not_blank(cls, value: object) -> object:
        return _strip_required_title(value)

    @field_validator("body", mode="before")
    @classmethod
    def strip_body(cls, value: object) -> object:
        return _strip_optional_text(value)


class NoteUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=200)
    body: str | None = Field(default=None, max_length=5000)

    @field_validator("title", mode="before")
    @classmethod
    def title_not_blank(cls, value: object) -> object:
        if value is None:
            return value
        return _strip_required_title(value)

    @field_validator("body", mode="before")
    @classmethod
    def strip_body(cls, value: object) -> object:
        return _strip_optional_text(value)


class NoteRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    title: str
    body: str
    created_at: datetime
