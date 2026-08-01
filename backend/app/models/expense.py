from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field

class ExpenseInDB(BaseModel):
    id: Optional[str] = Field(None, alias="_id")
    user_id: str
    amount: float
    category: str  # Food, Travel, Medical, Shopping, Bills, Other
    notes: Optional[str] = None
    receipt_file_id: str
    receipt_name: str
    receipt_view_link: str
    receipt_download_link: str
    expense_date: str  # YYYY-MM-DD
    month: str  # e.g., January, February... or 2026-08
    created_at: datetime = Field(default_factory=datetime.utcnow)

    class Config:
        populate_by_name = True
