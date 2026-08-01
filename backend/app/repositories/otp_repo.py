from motor.motor_asyncio import AsyncIOMotorDatabase
from typing import Optional, Dict, Any
from datetime import datetime

class OTPRepository:
    def __init__(self, db: AsyncIOMotorDatabase):
        self.collection = db["otp"]

    async def save_otp(self, email: str, code: str, purpose: str) -> Dict[str, Any]:
        # Delete existing OTPs for email and purpose
        await self.collection.delete_many({"email": email.lower(), "purpose": purpose})
        
        doc = {
            "email": email.lower(),
            "code": code,
            "purpose": purpose,
            "created_at": datetime.utcnow()
        }
        await self.collection.insert_one(doc)
        return doc

    async def verify_otp(self, email: str, code: str, purpose: str) -> bool:
        record = await self.collection.find_one({
            "email": email.lower(),
            "code": code,
            "purpose": purpose
        })
        if record:
            # Delete OTP once verified
            await self.collection.delete_one({"_id": record["_id"]})
            return True
        return False
