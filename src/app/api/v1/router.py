from fastapi import APIRouter

from app.api.v1 import auth, collective, user

api_router = APIRouter()
api_router.include_router(auth.router)
api_router.include_router(collective.router)
api_router.include_router(user.router)