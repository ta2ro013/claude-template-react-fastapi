from dataclasses import dataclass
from datetime import datetime
from uuid import UUID


@dataclass(frozen=True, slots=True)
class Note:
    id: UUID
    title: str
    body: str
    created_at: datetime


class NoteNotFoundError(Exception):
    def __init__(self, note_id: UUID) -> None:
        self.note_id = note_id
        super().__init__(f"Note {note_id} not found")
