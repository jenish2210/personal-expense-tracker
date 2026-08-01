from fastapi import APIRouter
from app.api.v1.endpoints import auth, users, expenses, files

api_router = APIRouter()

api_router.include_router(auth.router, prefix="/auth", tags=["Auth"])
api_router.include_router(users.router, prefix="/users", tags=["Users"])
api_router.include_router(expenses.router, prefix="/expenses", tags=["Expenses"])
api_router.include_router(files.router, prefix="/files", tags=["Files"])
