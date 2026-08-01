import random
import string
from motor.motor_asyncio import AsyncIOMotorDatabase
from app.repositories.otp_repo import OTPRepository
from app.services.email_service import EmailService
from app.database.redis import get_redis
from app.core.exceptions import RateLimitException, ValidationException
from app.core.logging import logger

class OTPService:
    def __init__(self, db: AsyncIOMotorDatabase):
        self.otp_repo = OTPRepository(db)

    @staticmethod
    def generate_otp_code() -> str:
        return "".join(random.choices(string.digits, k=6))

    async def send_otp(self, email: str, purpose: str) -> str:
        redis_client = get_redis()
        
        # Check cooldown & rate limit in Redis if available
        if redis_client:
            cooldown_key = f"otp_cooldown:{email}:{purpose}"
            rate_limit_key = f"otp_limit:{email}:{purpose}"
            
            if await redis_client.exists(cooldown_key):
                raise RateLimitException("Please wait 60 seconds before requesting another OTP.")
                
            count = await redis_client.get(rate_limit_key)
            if count and int(count) >= 5:
                raise RateLimitException("OTP request limit reached. Please try again after 1 hour.")

            # Set 60 sec cooldown & increment hour rate limit
            await redis_client.setex(cooldown_key, 60, "active")
            pipe = redis_client.pipeline()
            pipe.incr(rate_limit_key)
            pipe.expire(rate_limit_key, 3600)
            await pipe.execute()

        otp_code = self.generate_otp_code()
        await self.otp_repo.save_otp(email, otp_code, purpose)
        await EmailService.send_otp_email(email, otp_code, purpose)
        return otp_code

    async def verify_otp(self, email: str, code: str, purpose: str) -> bool:
        valid = await self.otp_repo.verify_otp(email, code, purpose)
        if not valid:
            raise ValidationException("Invalid or expired OTP code")
        return True
