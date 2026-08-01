import redis.asyncio as redis
from app.config.settings import settings
from app.core.logging import logger
from typing import Optional

class RedisManager:
    redis_client: Optional[redis.Redis] = None

redis_manager = RedisManager()

async def connect_to_redis():
    logger.info("Connecting to Redis...")
    try:
        redis_manager.redis_client = redis.Redis(
            host=settings.REDIS_HOST,
            port=settings.REDIS_PORT,
            decode_responses=True
        )
        await redis_manager.redis_client.ping()
        logger.info("Connected to Redis successfully.")
    except Exception as e:
        logger.warning(f"Could not connect to Redis: {e}. Running with fallback state.")
        redis_manager.redis_client = None

async def close_redis_connection():
    logger.info("Closing Redis connection...")
    if redis_manager.redis_client:
        await redis_manager.redis_client.close()
        logger.info("Redis connection closed.")

def get_redis() -> Optional[redis.Redis]:
    return redis_manager.redis_client
