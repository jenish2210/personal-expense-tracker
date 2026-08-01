from motor.motor_asyncio import AsyncIOMotorDatabase
from app.repositories.user_repo import UserRepository
from app.services.otp_service import OTPService
from app.auth.jwt import create_access_token, store_session, remove_session
from app.core.exceptions import ValidationException, NotFoundException
from typing import Dict, Any

class AuthService:
    def __init__(self, db: AsyncIOMotorDatabase):
        self.user_repo = UserRepository(db)
        self.otp_service = OTPService(db)

    async def initiate_registration(self, email: str) -> Dict[str, Any]:
        existing_user = await self.user_repo.find_by_email(email)
        if existing_user:
            raise ValidationException("Email already registered. Please login instead.")
        
        await self.otp_service.send_otp(email, purpose="register")
        return {"email": email, "message": "OTP sent to your email. Please verify to complete registration."}

    async def verify_registration(self, email: str, otp: str, name: str) -> Dict[str, Any]:
        await self.otp_service.verify_otp(email, otp, purpose="register")
        
        # Double check user non-existence
        existing_user = await self.user_repo.find_by_email(email)
        if existing_user:
            user = existing_user
        else:
            user = await self.user_repo.create_user(email, name)

        token = create_access_token(data={"sub": str(user["_id"]), "email": user["email"]})
        await store_session(str(user["_id"]), token)
        
        return {
            "access_token": token,
            "token_type": "bearer",
            "user": {
                "id": str(user["_id"]),
                "email": user["email"],
                "name": user["name"]
            }
        }

    async def initiate_login(self, email: str) -> Dict[str, Any]:
        user = await self.user_repo.find_by_email(email)
        if not user:
            raise NotFoundException("Email not registered. Please Register first.")
            
        await self.otp_service.send_otp(email, purpose="login")
        return {"email": email, "message": "Login OTP sent to your email."}

    async def verify_login(self, email: str, otp: str) -> Dict[str, Any]:
        await self.otp_service.verify_otp(email, otp, purpose="login")
        
        user = await self.user_repo.find_by_email(email)
        if not user:
            raise NotFoundException("User not found.")

        token = create_access_token(data={"sub": str(user["_id"]), "email": user["email"]})
        await store_session(str(user["_id"]), token)

        return {
            "access_token": token,
            "token_type": "bearer",
            "user": {
                "id": str(user["_id"]),
                "email": user["email"],
                "name": user["name"]
            }
        }

    async def logout(self, user_id: str, token: str) -> None:
        await remove_session(user_id, token)
