from fastapi import Depends, Header
from motor.motor_asyncio import AsyncIOMotorDatabase
from app.dependencies.db import get_db
from app.auth.jwt import decode_access_token, validate_session
from app.repositories.user_repo import UserRepository
from app.core.exceptions import UnauthorizedException
from typing import Dict, Any, Tuple

async def get_current_user_and_token(
    authorization: str = Header(..., alias="Authorization"),
    db: AsyncIOMotorDatabase = Depends(get_db)
) -> Tuple[Dict[str, Any], str]:
    if not authorization or not authorization.startswith("Bearer "):
        raise UnauthorizedException("Missing or invalid Authorization header format. Expected 'Bearer <token>'")

    token = authorization.split(" ")[1]
    payload = decode_access_token(token)

    user_id = payload.get("sub")
    if not user_id:
        raise UnauthorizedException("Invalid token payload: missing user ID")

    # Check session in Redis
    is_valid = await validate_session(user_id, token)
    if not is_valid:
        raise UnauthorizedException("Session has been invalidated or logged out. Please login again.")

    user_repo = UserRepository(db)
    user = await user_repo.find_by_id(user_id)
    if not user:
        raise UnauthorizedException("User associated with token no longer exists.")

    return user, token

async def get_current_user(
    user_and_token: Tuple[Dict[str, Any], str] = Depends(get_current_user_and_token)
) -> Dict[str, Any]:
    user, _ = user_and_token
    return user
