from uuid import UUID

from fastapi import APIRouter, Response, status

from app.api.deps import NoteSvc
from app.domain.note import Note
from app.schemas.note import NoteCreate, NoteRead, NoteUpdate

router = APIRouter(prefix="/notes", tags=["notes"])


def _to_read(note: Note) -> NoteRead:
    return NoteRead.model_validate(note)


@router.get("", response_model=list[NoteRead])
def list_notes(service: NoteSvc) -> list[NoteRead]:
    return [_to_read(note) for note in service.list_notes()]


@router.post("", response_model=NoteRead, status_code=status.HTTP_201_CREATED)
def create_note(payload: NoteCreate, service: NoteSvc) -> NoteRead:
    note = service.create_note(title=payload.title, body=payload.body)
    return _to_read(note)


@router.get("/{note_id}", response_model=NoteRead)
def get_note(note_id: UUID, service: NoteSvc) -> NoteRead:
    return _to_read(service.get_note(note_id))


@router.patch("/{note_id}", response_model=NoteRead)
def update_note(note_id: UUID, payload: NoteUpdate, service: NoteSvc) -> NoteRead:
    note = service.update_note(note_id, title=payload.title, body=payload.body)
    return _to_read(note)


@router.delete("/{note_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_note(note_id: UUID, service: NoteSvc) -> Response:
    service.delete_note(note_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
