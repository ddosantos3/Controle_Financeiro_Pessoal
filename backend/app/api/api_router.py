from fastapi import APIRouter

from app.api.routes import analytics, auth, categories, entries, goals, health

api_router = APIRouter()
api_router.include_router(health.router, tags=["health"])
api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(categories.router, prefix="/categories", tags=["categories"])
api_router.include_router(entries.router, prefix="/entries", tags=["entries"])
api_router.include_router(goals.router, prefix="/goals", tags=["goals"])
api_router.include_router(analytics.router, tags=["analytics"])
