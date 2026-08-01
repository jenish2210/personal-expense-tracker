import math
from datetime import datetime
from typing import Dict, Any, Optional, List, Tuple
from fastapi import UploadFile
from motor.motor_asyncio import AsyncIOMotorDatabase

from app.repositories.expense_repo import ExpenseRepository
from app.services.gdrive_service import gdrive_service
from app.utils.validators import validate_receipt_file, validate_month
from app.database.redis import get_redis
from app.core.exceptions import NotFoundException, ValidationException
from app.core.logging import logger

MONTH_NAMES = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December"
]

def parse_month_name(date_str: str) -> str:
    try:
        dt = datetime.strptime(date_str, "%Y-%m-%d")
        return MONTH_NAMES[dt.month - 1]
    except Exception:
        # Fallback if already month name or current month
        if date_str in MONTH_NAMES:
            return date_str
        return MONTH_NAMES[datetime.now().month - 1]

class ExpenseService:
    def __init__(self, db: AsyncIOMotorDatabase):
        self.expense_repo = ExpenseRepository(db)

    async def add_expense(
        self,
        user_id: str,
        amount: float,
        category: str,
        expense_date: str,
        receipt_file: UploadFile,
        notes: Optional[str] = None
    ) -> Dict[str, Any]:
        # Validation
        if amount <= 0:
            raise ValidationException("Expense amount must be strictly greater than 0")
        await validate_receipt_file(receipt_file)
        
        month = parse_month_name(expense_date)

        # Upload receipt to Google Drive
        gdrive_meta = await gdrive_service.upload_file(receipt_file)

        expense_data = {
            "user_id": user_id,
            "amount": float(amount),
            "category": category,
            "notes": notes,
            "receipt_file_id": gdrive_meta["receipt_file_id"],
            "receipt_name": gdrive_meta["receipt_name"],
            "receipt_view_link": gdrive_meta["receipt_view_link"],
            "receipt_download_link": gdrive_meta["receipt_download_link"],
            "expense_date": expense_date,
            "month": month
        }

        created = await self.expense_repo.create(expense_data)

        # Invalidate/recalculate total in Redis
        await self.recalculate_and_cache_total(user_id, month)

        return created

    async def get_expenses(
        self,
        user_id: str,
        month: Optional[str] = None,
        category: Optional[str] = None,
        search: Optional[str] = None,
        sort_by: str = "newest",
        page: int = 1,
        page_size: int = 10
    ) -> Dict[str, Any]:
        items, total_count, total_amount = await self.expense_repo.find_expenses(
            user_id=user_id,
            month=month,
            category=category,
            search=search,
            sort_by=sort_by,
            page=page,
            page_size=page_size
        )

        total_pages = math.ceil(total_count / page_size) if total_count > 0 else 1

        return {
            "items": items,
            "total_count": total_count,
            "page": page,
            "page_size": page_size,
            "total_pages": total_pages,
            "total_amount": total_amount
        }

    async def get_expense_by_id(self, expense_id: str, user_id: str) -> Dict[str, Any]:
        expense = await self.expense_repo.find_by_id(expense_id, user_id)
        if not expense:
            raise NotFoundException("Expense record not found")
        return expense

    async def delete_expense(self, expense_id: str, user_id: str) -> bool:
        expense = await self.expense_repo.find_by_id(expense_id, user_id)
        if not expense:
            raise NotFoundException("Expense record not found")

        # Delete Google Drive file
        if expense.get("receipt_file_id"):
            await gdrive_service.delete_file(expense["receipt_file_id"])

        deleted = await self.expense_repo.delete(expense_id, user_id)

        # Recalculate total in Redis
        await self.recalculate_and_cache_total(user_id, expense["month"])

        return deleted

    async def get_monthly_total(self, user_id: str, month: str) -> Dict[str, Any]:
        redis_client = get_redis()
        cache_key = f"expense_total:{user_id}:{month}"

        if redis_client:
            cached_total = await redis_client.get(cache_key)
            if cached_total is not None:
                total_val = float(cached_total)
                breakdown = await self.expense_repo.get_category_breakdown(user_id, month)
                formatted_breakdown = self._format_breakdown(breakdown, total_val)
                return {
                    "month": month,
                    "total_amount": total_val,
                    "category_breakdown": formatted_breakdown
                }

        # Calculate from Database if cache miss
        total_val = await self.recalculate_and_cache_total(user_id, month)
        breakdown = await self.expense_repo.get_category_breakdown(user_id, month)
        formatted_breakdown = self._format_breakdown(breakdown, total_val)

        return {
            "month": month,
            "total_amount": total_val,
            "category_breakdown": formatted_breakdown
        }

    async def recalculate_and_cache_total(self, user_id: str, month: str) -> float:
        total_amount = await self.expense_repo.calculate_monthly_total(user_id, month)
        redis_client = get_redis()
        if redis_client:
            cache_key = f"expense_total:{user_id}:{month}"
            await redis_client.setex(cache_key, 86400, str(total_amount))
        return total_amount

    def _format_breakdown(self, breakdown: List[Dict[str, Any]], total: float) -> List[Dict[str, Any]]:
        result = []
        for b in breakdown:
            cat_amt = b["amount"]
            pct = round((cat_amt / total * 100), 2) if total > 0 else 0.0
            result.append({
                "category": b["category"],
                "amount": cat_amt,
                "percentage": pct
            })
        return result
