from fastapi import APIRouter, Depends
from motor.motor_asyncio import AsyncIOMotorDatabase

from app.dependencies.db import get_db
from app.dependencies.auth import get_current_user_and_token
from app.schemas.otp import (
    RegisterInitiateRequest,
    RegisterVerifyRequest,
    LoginInitiateRequest,
    LoginVerifyRequest
)
from app.schemas.response import APIResponse
from app.services.auth_service import AuthService
from app.utils.validators import validate_email, validate_name, validate_otp
from typing import Dict, Any, Tuple

router = APIRouter()

@router.post("/register", response_model=APIResponse)
async def register_initiate(
    payload: RegisterInitiateRequest,
    db: AsyncIOMotorDatabase = Depends(get_db)
):
    email = validate_email(payload.email)
    auth_service = AuthService(db)
    result = await auth_service.initiate_registration(email)
    return APIResponse.ok(data=result, message="OTP sent successfully for registration.")

@router.post("/register/verify", response_model=APIResponse)
async def register_verify(
    payload: RegisterVerifyRequest,
    db: AsyncIOMotorDatabase = Depends(get_db)
):
    email = validate_email(payload.email)
    otp = validate_otp(payload.otp)
    name = validate_name(payload.name)
    
    auth_service = AuthService(db)
    result = await auth_service.verify_registration(email=email, otp=otp, name=name)
    return APIResponse.ok(data=result, message="Registration successful. Welcome!")

@router.post("/login", response_model=APIResponse)
async def login_initiate(
    payload: LoginInitiateRequest,
    db: AsyncIOMotorDatabase = Depends(get_db)
):
    email = validate_email(payload.email)
    auth_service = AuthService(db)
    result = await auth_service.initiate_login(email)
    return APIResponse.ok(data=result, message="Login OTP sent successfully.")

@router.post("/login/verify", response_model=APIResponse)
async def login_verify(
    payload: LoginVerifyRequest,
    db: AsyncIOMotorDatabase = Depends(get_db)
):
    email = validate_email(payload.email)
    otp = validate_otp(payload.otp)
    
    auth_service = AuthService(db)
    result = await auth_service.verify_login(email=email, otp=otp)
    return APIResponse.ok(data=result, message="Login successful.")

@router.post("/logout", response_model=APIResponse)
async def logout(
    user_and_token: Tuple[Dict[str, Any], str] = Depends(get_current_user_and_token),
    db: AsyncIOMotorDatabase = Depends(get_db)
):
    user, token = user_and_token
    auth_service = AuthService(db)
    await auth_service.logout(user_id=str(user["_id"]), token=token)
    return APIResponse.ok(message="Successfully logged out.")
