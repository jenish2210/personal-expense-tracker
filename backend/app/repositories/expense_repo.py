from motor.motor_asyncio import AsyncIOMotorDatabase
from bson import ObjectId
from typing import Optional, Dict, Any, List, Tuple
from datetime import datetime

class ExpenseRepository:
    def __init__(self, db: AsyncIOMotorDatabase):
        self.collection = db["expenses"]

    async def create(self, expense_data: Dict[str, Any]) -> Dict[str, Any]:
        expense_data["created_at"] = datetime.utcnow()
        result = await self.collection.insert_one(expense_data)
        expense_data["_id"] = str(result.inserted_id)
        return expense_data

    async def find_by_id(self, expense_id: str, user_id: str) -> Optional[Dict[str, Any]]:
        if not ObjectId.is_valid(expense_id):
            return None
        doc = await self.collection.find_one({"_id": ObjectId(expense_id), "user_id": user_id})
        if doc:
            doc["_id"] = str(doc["_id"])
        return doc

    async def delete(self, expense_id: str, user_id: str) -> bool:
        if not ObjectId.is_valid(expense_id):
            return False
        result = await self.collection.delete_one({"_id": ObjectId(expense_id), "user_id": user_id})
        return result.deleted_count > 0

    async def find_expenses(
        self,
        user_id: str,
        month: Optional[str] = None,
        category: Optional[str] = None,
        search: Optional[str] = None,
        sort_by: str = "newest",  # newest, oldest, highest, lowest
        page: int = 1,
        page_size: int = 10
    ) -> Tuple[List[Dict[str, Any]], int, float]:
        query: Dict[str, Any] = {"user_id": user_id}
        
        if month:
            query["month"] = month
        if category:
            query["category"] = category
        if search:
            query["$or"] = [
                {"notes": {"$regex": search, "$options": "i"}},
                {"category": {"$regex": search, "$options": "i"}}
            ]

        # Sorting logic
        sort_field = [("created_at", -1)]
        if sort_by == "oldest":
            sort_field = [("created_at", 1)]
        elif sort_by == "highest":
            sort_field = [("amount", -1)]
        elif sort_by == "lowest":
            sort_field = [("amount", 1)]

        total_count = await self.collection.count_documents(query)
        
        # Total amount calculation for filtered expenses
        pipeline = [{"$match": query}, {"$group": {"_id": None, "total": {"$sum": "$amount"}}}]
        agg_result = await self.collection.aggregate(pipeline).to_list(length=1)
        total_amount = agg_result[0]["total"] if agg_result else 0.0

        skip = (page - 1) * page_size
        cursor = self.collection.find(query).sort(sort_field).skip(skip).limit(page_size)
        items = await cursor.to_list(length=page_size)
        
        for item in items:
            item["_id"] = str(item["_id"])
            
        return items, total_count, total_amount

    async def get_all_for_export(
        self, user_id: str, month: Optional[str] = None
    ) -> List[Dict[str, Any]]:
        query: Dict[str, Any] = {"user_id": user_id}
        if month:
            query["month"] = month
        cursor = self.collection.find(query).sort("created_at", -1)
        items = await cursor.to_list(length=1000)
        for item in items:
            item["_id"] = str(item["_id"])
        return items

    async def calculate_monthly_total(self, user_id: str, month: str) -> float:
        pipeline = [
            {"$match": {"user_id": user_id, "month": month}},
            {"$group": {"_id": None, "total": {"$sum": "$amount"}}}
        ]
        result = await self.collection.aggregate(pipeline).to_list(length=1)
        return result[0]["total"] if result else 0.0

    async def get_category_breakdown(self, user_id: str, month: str) -> List[Dict[str, Any]]:
        pipeline = [
            {"$match": {"user_id": user_id, "month": month}},
            {"$group": {"_id": "$category", "amount": {"$sum": "$amount"}}}
        ]
        results = await self.collection.aggregate(pipeline).to_list(length=100)
        return [{"category": r["_id"], "amount": r["amount"]} for r in results]
