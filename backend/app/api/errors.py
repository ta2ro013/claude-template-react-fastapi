from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.domain.note import NoteNotFoundError


def register_exception_handlers(app: FastAPI) -> None:
    @app.exception_handler(NoteNotFoundError)
    async def note_not_found(_request: Request, exc: NoteNotFoundError) -> JSONResponse:
        return JSONResponse(
            status_code=404,
            content={"detail": f"Note {exc.note_id} not found"},
        )
