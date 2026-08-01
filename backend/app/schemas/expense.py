from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime

ALLOWED_CATEGORIES = ["Food", "Travel", "Medical", "Shopping", "Bills", "Other"]

class ExpenseCreateForm(BaseModel):
    amount: float = Field(..., gt=0, description="Amount must be greater than 0")
    category: str = Field(..., description="Expense category")
    expense_date: str = Field(..., description="Expense date (YYYY-MM-DD)")
    notes: Optional[str] = Field(None, max_length=500)

class ExpenseResponse(BaseModel):
    id: str
    user_id: str
    amount: float
    category: str
    notes: Optional[str] = None
    receipt_file_id: str
    receipt_name: str
    receipt_view_link: str
    receipt_download_link: str
    expense_date: str
    month: str
    created_at: datetime

class ExpenseListResponse(BaseModel):
    items: List[ExpenseResponse]
    total_count: int
    page: int
    page_size: int
    total_pages: int
    total_amount: float

class CategoryBreakdown(BaseModel):
    category: str
    amount: float
    percentage: float

class ExpenseTotalResponse(BaseModel):
    month: str
    total_amount: float
    category_breakdown: List[CategoryBreakdown]
