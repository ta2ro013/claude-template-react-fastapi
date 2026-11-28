from typing import Annotated

from fastapi import Depends, Request

from app.services.note_service import NoteService


def get_note_service(request: Request) -> NoteService:
    service = request.app.state.note_service
    if not isinstance(service, NoteService):
        raise RuntimeError("note service is not configured")
    return service


NoteSvc = Annotated[NoteService, Depends(get_note_service)]
