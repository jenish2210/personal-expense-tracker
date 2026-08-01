from fastapi import APIRouter, Depends
from motor.motor_asyncio import AsyncIOMotorDatabase
from datetime import datetime

from app.dependencies.db import get_db
from app.dependencies.auth import get_current_user
from app.schemas.response import APIResponse
from app.services.expense_service import ExpenseService, parse_month_name
from typing import Dict, Any

router = APIRouter()

@router.get("/me", response_model=APIResponse)
async def get_current_user_profile(
    current_user: Dict[str, Any] = Depends(get_current_user),
    db: AsyncIOMotorDatabase = Depends(get_db)
):
    user_id = str(current_user["_id"])
    current_month = parse_month_name(datetime.now().strftime("%Y-%m-%d"))

    expense_service = ExpenseService(db)
    monthly_data = await expense_service.get_monthly_total(user_id, current_month)

    profile_data = {
        "name": current_user["name"],
        "email": current_user["email"],
        "current_month": current_month,
        "current_month_total": monthly_data["total_amount"],
        "category_breakdown": monthly_data["category_breakdown"]
    }

    return APIResponse.ok(data=profile_data, message="User profile retrieved successfully.")
