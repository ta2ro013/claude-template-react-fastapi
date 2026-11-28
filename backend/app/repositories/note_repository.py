import threading
from typing import Protocol
from uuid import UUID

from app.domain.note import Note


class NoteRepository(Protocol):
    """Storage port for notes. Add a new class in this package to swap the database."""

    def list_notes(self) -> list[Note]: ...

    def get(self, note_id: UUID) -> Note | None: ...

    def add(self, note: Note) -> None: ...

    def save(self, note: Note) -> bool: ...

    def delete(self, note_id: UUID) -> bool: ...


class InMemoryNoteRepository:
    """Process-local store used by the sample app and tests.

    Data disappears when the process exits. Replace this class, not the service,
    when a prototype needs a real database.
    """

    def __init__(self) -> None:
        self._notes: dict[UUID, Note] = {}
        self._lock = threading.Lock()

    def list_notes(self) -> list[Note]:
        with self._lock:
            return list(self._notes.values())

    def get(self, note_id: UUID) -> Note | None:
        with self._lock:
            return self._notes.get(note_id)

    def add(self, note: Note) -> None:
        with self._lock:
            self._notes[note.id] = note

    def save(self, note: Note) -> bool:
        with self._lock:
            if note.id not in self._notes:
                return False
            self._notes[note.id] = note
            return True

    def delete(self, note_id: UUID) -> bool:
        with self._lock:
            return self._notes.pop(note_id, None) is not None
