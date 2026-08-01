from pydantic import BaseModel, EmailStr, Field
from datetime import datetime

class UserBase(BaseModel):
    email: EmailStr

class UserCreate(UserBase):
    name: str = Field(..., min_length=3, max_length=50)

class UserResponse(BaseModel):
    id: str
    email: str
    name: str
    created_at: datetime

class UserProfileResponse(BaseModel):
    name: str
    email: str
    current_month_total: float
