from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field

class OTPInDB(BaseModel):
    id: Optional[str] = Field(None, alias="_id")
    email: str
    code: str
    purpose: str  # register or login
    created_at: datetime = Field(default_factory=datetime.utcnow)

    class Config:
        populate_by_name = True
