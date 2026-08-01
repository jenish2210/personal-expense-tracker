import jwt
from datetime import datetime, timedelta, timezone
from typing import Optional, Dict, Any
from app.config.settings import settings
from app.database.redis import get_redis
from app.core.exceptions import UnauthorizedException
from app.core.logging import logger

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(seconds=settings.JWT_EXPIRE_SECONDS)
        
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, settings.JWT_SECRET, algorithm=settings.JWT_ALGORITHM)
    return encoded_jwt

def decode_access_token(token: str) -> Dict[str, Any]:
    try:
        payload = jwt.decode(token, settings.JWT_SECRET, algorithms=[settings.JWT_ALGORITHM])
        return payload
    except jwt.ExpiredSignatureError:
        raise UnauthorizedException("Session has expired. Please login again.")
    except jwt.PyJWTError:
        raise UnauthorizedException("Invalid authentication token.")

async def store_session(user_id: str, token: str) -> None:
    redis_client = get_redis()
    if redis_client:
        session_key = f"session:{user_id}:{token}"
        await redis_client.setex(session_key, settings.JWT_EXPIRE_SECONDS, "active")

async def validate_session(user_id: str, token: str) -> bool:
    redis_client = get_redis()
    if not redis_client:
        return True  # Fallback if Redis is unavailable
    session_key = f"session:{user_id}:{token}"
    exists = await redis_client.exists(session_key)
    return exists > 0

async def remove_session(user_id: str, token: str) -> None:
    redis_client = get_redis()
    if redis_client:
        session_key = f"session:{user_id}:{token}"
        await redis_client.delete(session_key)
