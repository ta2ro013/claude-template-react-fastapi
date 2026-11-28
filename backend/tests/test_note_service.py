from datetime import UTC, datetime, timedelta
from uuid import UUID

import pytest

from app.domain.note import NoteNotFoundError
from app.repositories.note_repository import InMemoryNoteRepository
from app.services.note_service import NoteService

NOTE_ID = UUID("00000000-0000-0000-0000-000000000001")
OTHER_ID = UUID("00000000-0000-0000-0000-000000000002")


def test_create_lists_newest_first() -> None:
    clock = iter(
        [
            datetime(2026, 1, 1, tzinfo=UTC),
            datetime(2026, 1, 2, tzinfo=UTC),
        ]
    )
    ids = iter([NOTE_ID, OTHER_ID])
    service = NoteService(
        InMemoryNoteRepository(),
        clock=lambda: next(clock),
        ids=lambda: next(ids),
    )

    first = service.create_note(title="古い", body="")
    second = service.create_note(title="新しい", body="本文")

    assert service.list_notes() == [second, first]
    assert first.created_at + timedelta(days=1) == second.created_at


def test_update_replaces_only_given_fields() -> None:
    service = NoteService(
        InMemoryNoteRepository(),
        clock=lambda: datetime(2026, 1, 1, tzinfo=UTC),
        ids=lambda: NOTE_ID,
    )
    service.create_note(title="題", body="本文")

    updated = service.update_note(NOTE_ID, title="新しい題", body=None)

    assert updated.title == "新しい題"
    assert updated.body == "本文"


def test_missing_note_raises() -> None:
    service = NoteService(InMemoryNoteRepository())
    with pytest.raises(NoteNotFoundError):
        service.get_note(NOTE_ID)
