from fastapi import APIRouter
from app.api import nlq


api_router = APIRouter()


@api_router.get("/status", tags=["health"])
def status() -> dict:
    return {"service": "fleet-tracking", "status": "ok"}

api_router.include_router(nlq.router)


