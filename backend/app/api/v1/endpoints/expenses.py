from fastapi import APIRouter, Depends, Form, UploadFile, File, Query, Response
from fastapi.responses import StreamingResponse
from motor.motor_asyncio import AsyncIOMotorDatabase
from typing import Optional, Dict, Any, List
from datetime import datetime

from app.dependencies.db import get_db
from app.dependencies.auth import get_current_user
from app.schemas.response import APIResponse
from app.services.expense_service import ExpenseService, parse_month_name
from app.repositories.expense_repo import ExpenseRepository
from app.utils.csv_exporter import generate_expenses_csv
from app.utils.pdf_generator import generate_expenses_pdf
from app.core.exceptions import ValidationException

router = APIRouter()

@router.post("", response_model=APIResponse)
async def create_expense(
    amount: float = Form(...),
    category: str = Form(...),
    expense_date: str = Form(...),
    notes: Optional[str] = Form(None),
    receipt: UploadFile = File(...),
    current_user: Dict[str, Any] = Depends(get_current_user),
    db: AsyncIOMotorDatabase = Depends(get_db)
):
    expense_service = ExpenseService(db)
    result = await expense_service.add_expense(
        user_id=str(current_user["_id"]),
        amount=amount,
        category=category,
        expense_date=expense_date,
        receipt_file=receipt,
        notes=notes
    )
    return APIResponse.ok(data=result, message="Expense recorded successfully.")

@router.get("", response_model=APIResponse)
async def list_expenses(
    month: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    search: Optional[str] = Query(None),
    sort_by: str = Query("newest"),
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    current_user: Dict[str, Any] = Depends(get_current_user),
    db: AsyncIOMotorDatabase = Depends(get_db)
):
    expense_service = ExpenseService(db)
    result = await expense_service.get_expenses(
        user_id=str(current_user["_id"]),
        month=month,
        category=category,
        search=search,
        sort_by=sort_by,
        page=page,
        page_size=page_size
    )
    return APIResponse.ok(data=result, message="Expenses retrieved successfully.")

@router.get("/total", response_model=APIResponse)
async def get_expense_total(
    month: Optional[str] = Query(None),
    current_user: Dict[str, Any] = Depends(get_current_user),
    db: AsyncIOMotorDatabase = Depends(get_db)
):
    target_month = month if month else parse_month_name(datetime.now().strftime("%Y-%m-%d"))
    expense_service = ExpenseService(db)
    result = await expense_service.get_monthly_total(str(current_user["_id"]), target_month)
    return APIResponse.ok(data=result, message="Expense total calculated successfully.")

@router.get("/export/csv")
async def export_csv(
    month: Optional[str] = Query(None),
    current_user: Dict[str, Any] = Depends(get_current_user),
    db: AsyncIOMotorDatabase = Depends(get_db)
):
    repo = ExpenseRepository(db)
    expenses = await repo.get_all_for_export(str(current_user["_id"]), month)
    csv_content = generate_expenses_csv(expenses)
    
    filename = f"expenses_{month or 'all'}.csv"
    return Response(
        content=csv_content,
        media_type="text/csv",
        headers={"Content-Disposition": f"attachment; filename={filename}"}
    )

@router.get("/export/pdf")
async def export_pdf(
    month: Optional[str] = Query(None),
    current_user: Dict[str, Any] = Depends(get_current_user),
    db: AsyncIOMotorDatabase = Depends(get_db)
):
    repo = ExpenseRepository(db)
    target_month = month or parse_month_name(datetime.now().strftime("%Y-%m-%d"))
    expenses = await repo.get_all_for_export(str(current_user["_id"]), month)
    
    pdf_buffer = generate_expenses_pdf(expenses, target_month, current_user["name"])
    filename = f"expenses_{target_month}.pdf"
    
    return StreamingResponse(
        pdf_buffer,
        media_type="application/pdf",
        headers={"Content-Disposition": f"attachment; filename={filename}"}
    )

@router.get("/{id}", response_model=APIResponse)
async def get_expense(
    id: str,
    current_user: Dict[str, Any] = Depends(get_current_user),
    db: AsyncIOMotorDatabase = Depends(get_db)
):
    expense_service = ExpenseService(db)
    result = await expense_service.get_expense_by_id(id, str(current_user["_id"]))
    return APIResponse.ok(data=result, message="Expense detail retrieved.")

@router.delete("/{id}", response_model=APIResponse)
async def delete_expense(
    id: str,
    current_user: Dict[str, Any] = Depends(get_current_user),
    db: AsyncIOMotorDatabase = Depends(get_db)
):
    expense_service = ExpenseService(db)
    await expense_service.delete_expense(id, str(current_user["_id"]))
    return APIResponse.ok(message="Expense record deleted successfully.")
