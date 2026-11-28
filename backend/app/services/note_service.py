from collections.abc import Callable
from datetime import UTC, datetime
from uuid import UUID, uuid4

from app.domain.note import Note, NoteNotFoundError
from app.repositories.note_repository import NoteRepository


class NoteService:
    def __init__(
        self,
        repository: NoteRepository,
        *,
        clock: Callable[[], datetime] | None = None,
        ids: Callable[[], UUID] | None = None,
    ) -> None:
        self._repository = repository
        self._clock = clock or (lambda: datetime.now(UTC))
        self._ids = ids or uuid4

    def list_notes(self) -> list[Note]:
        notes = self._repository.list_notes()
        return sorted(notes, key=lambda note: note.created_at, reverse=True)

    def get_note(self, note_id: UUID) -> Note:
        note = self._repository.get(note_id)
        if note is None:
            raise NoteNotFoundError(note_id)
        return note

    def create_note(self, *, title: str, body: str) -> Note:
        note = Note(id=self._ids(), title=title, body=body, created_at=self._clock())
        self._repository.add(note)
        return note

    def update_note(self, note_id: UUID, *, title: str | None, body: str | None) -> Note:
        current = self.get_note(note_id)
        updated = Note(
            id=current.id,
            title=current.title if title is None else title,
            body=current.body if body is None else body,
            created_at=current.created_at,
        )
        if not self._repository.save(updated):
            raise NoteNotFoundError(note_id)
        return updated

    def delete_note(self, note_id: UUID) -> None:
        self.get_note(note_id)
        deleted = self._repository.delete(note_id)
        if not deleted:
            raise NoteNotFoundError(note_id)
