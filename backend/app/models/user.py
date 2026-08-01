from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field

class UserInDB(BaseModel):
    id: Optional[str] = Field(None, alias="_id")
    email: str
    name: str
    created_at: datetime = Field(default_factory=datetime.utcnow)

    class Config:
        populate_by_name = True
