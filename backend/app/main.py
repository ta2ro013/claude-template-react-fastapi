from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.errors import register_exception_handlers
from app.api.router import api_router
from app.core.config import Settings, get_settings
from app.repositories.note_repository import InMemoryNoteRepository
from app.services.note_service import NoteService


def create_app(settings: Settings | None = None) -> FastAPI:
    """Build a new application. Tests call this so each case gets a fresh store."""
    resolved = settings or get_settings()
    app = FastAPI(title=resolved.name)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=resolved.cors_origins,
        allow_credentials=False,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    app.state.settings = resolved
    app.state.note_service = NoteService(InMemoryNoteRepository())
    register_exception_handlers(app)
    app.include_router(api_router, prefix="/api")
    return app


app = create_app()
