from fastapi import APIRouter

from app.api.routes import health, notes

api_router = APIRouter()
api_router.include_router(health.router)
api_router.include_router(notes.router)
