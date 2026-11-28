from datetime import UTC, datetime
from uuid import UUID

import pytest

from app.domain.note import NoteNotFoundError
from app.repositories.note_repository import InMemoryNoteRepository
from app.services.note_service import NoteService

NOTE_ID = UUID("00000000-0000-0000-0000-000000000001")
OTHER_ID = UUID("00000000-0000-0000-0000-000000000002")


def test_list_notes_returns_newest_first() -> None:
    # --------
    # Arrange
    # --------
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
    older = service.create_note(title="古い", body="")
    newer = service.create_note(title="新しい", body="本文")

    # --------
    # Act
    # --------
    listed = service.list_notes()

    # --------
    # Assert
    # --------
    assert listed == [newer, older]


def test_update_replaces_only_given_fields() -> None:
    # --------
    # Arrange
    # --------
    service = NoteService(
        InMemoryNoteRepository(),
        clock=lambda: datetime(2026, 1, 1, tzinfo=UTC),
        ids=lambda: NOTE_ID,
    )
    service.create_note(title="題", body="本文")

    # --------
    # Act
    # --------
    updated = service.update_note(NOTE_ID, title="新しい題", body=None)

    # --------
    # Assert
    # --------
    assert updated.title == "新しい題"
    assert updated.body == "本文"


def test_missing_note_raises() -> None:
    # --------
    # Arrange
    # --------
    service = NoteService(InMemoryNoteRepository())

    # --------
    # Act
    # --------
    with pytest.raises(NoteNotFoundError) as raised:
        service.get_note(NOTE_ID)

    # --------
    # Assert
    # --------
    assert raised.value.note_id == NOTE_ID
