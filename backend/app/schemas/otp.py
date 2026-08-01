from pydantic import BaseModel, EmailStr, Field
from typing import Optional

class RegisterInitiateRequest(BaseModel):
    email: EmailStr

class RegisterVerifyRequest(BaseModel):
    email: EmailStr
    otp: str = Field(..., min_length=6, max_length=6)
    name: str = Field(..., min_length=3, max_length=50)

class LoginInitiateRequest(BaseModel):
    email: EmailStr

class LoginVerifyRequest(BaseModel):
    email: EmailStr
    otp: str = Field(..., min_length=6, max_length=6)

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: dict
