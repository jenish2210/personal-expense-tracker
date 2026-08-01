from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase
from app.config.settings import settings
from app.core.logging import logger
from pymongo import ASCENDING, DESCENDING

class MongoDBManager:
    client: AsyncIOMotorClient = None
    db: AsyncIOMotorDatabase = None

mongodb_manager = MongoDBManager()

async def connect_to_mongo():
    logger.info("Connecting to MongoDB...")
    mongodb_manager.client = AsyncIOMotorClient(settings.MONGODB_URL)
    mongodb_manager.db = mongodb_manager.client[settings.DATABASE_NAME]
    
    # Initialize indexes
    await init_indexes()
    logger.info("Connected to MongoDB successfully.")

async def close_mongo_connection():
    logger.info("Closing MongoDB connection...")
    if mongodb_manager.client:
        mongodb_manager.client.close()
        logger.info("MongoDB connection closed.")

async def init_indexes():
    db = mongodb_manager.db
    # Users index: email unique
    await db["users"].create_index([("email", ASCENDING)], unique=True)
    
    # Expenses index: user_id, month, created_at
    await db["expenses"].create_index([
        ("user_id", ASCENDING),
        ("month", ASCENDING),
        ("created_at", DESCENDING)
    ])
    await db["expenses"].create_index([("user_id", ASCENDING)])
    
    # OTP index: created_at TTL index 300s (5 minutes)
    await db["otp"].create_index([("created_at", ASCENDING)], expireAfterSeconds=300)
    await db["otp"].create_index([("email", ASCENDING), ("purpose", ASCENDING)])

def get_database() -> AsyncIOMotorDatabase:
    return mongodb_manager.db
