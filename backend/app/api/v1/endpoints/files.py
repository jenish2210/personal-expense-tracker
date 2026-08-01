import os
from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import FileResponse, RedirectResponse
from motor.motor_asyncio import AsyncIOMotorDatabase
from app.dependencies.db import get_db
from app.services.expense_service import ExpenseService
from app.services.gdrive_service import LOCAL_RECEIPTS_DIR
from app.core.exceptions import NotFoundException

router = APIRouter()

@router.get("/preview/{filename}")
async def preview_local_file(filename: str):
    file_path = os.path.join(LOCAL_RECEIPTS_DIR, filename)
    if not os.path.exists(file_path):
        raise NotFoundException("File not found on local storage")
    return FileResponse(file_path)

@router.get("/{expense_id}")
async def view_file(
    expense_id: str,
    db: AsyncIOMotorDatabase = Depends(get_db)
):
    # Lookup expense
    expense_service = ExpenseService(db)
    # Search collection without user_id filter or via DB repo
    repo = expense_service.expense_repo
    doc = await repo.collection.find_one({"_id": expense_service.expense_repo.collection.codec_options.type_registry.default_object_id_converter(expense_id) if len(expense_id) == 24 else expense_id})
    
    if not doc:
        # Check if expense_id is filename
        file_path = os.path.join(LOCAL_RECEIPTS_DIR, expense_id)
        if os.path.exists(file_path):
            return FileResponse(file_path)
        raise NotFoundException("Receipt file not found")

    view_link = doc.get("receipt_view_link")
    if view_link and view_link.startswith("http"):
        return RedirectResponse(url=view_link)

    file_id = doc.get("receipt_file_id")
    file_path = os.path.join(LOCAL_RECEIPTS_DIR, file_id)
    if os.path.exists(file_path):
        return FileResponse(file_path, filename=doc.get("receipt_name"))

    raise NotFoundException("Receipt preview link unavailable")

@router.get("/download/{expense_id}")
async def download_file(
    expense_id: str,
    db: AsyncIOMotorDatabase = Depends(get_db)
):
    expense_service = ExpenseService(db)
    repo = expense_service.expense_repo
    doc = await repo.collection.find_one({"_id": expense_service.expense_repo.collection.codec_options.type_registry.default_object_id_converter(expense_id) if len(expense_id) == 24 else expense_id})

    if not doc:
        file_path = os.path.join(LOCAL_RECEIPTS_DIR, expense_id)
        if os.path.exists(file_path):
            return FileResponse(file_path, filename=expense_id)
        raise NotFoundException("Receipt file not found")

    download_link = doc.get("receipt_download_link")
    if download_link and download_link.startswith("http"):
        return RedirectResponse(url=download_link)

    file_id = doc.get("receipt_file_id")
    file_path = os.path.join(LOCAL_RECEIPTS_DIR, file_id)
    if os.path.exists(file_path):
        return FileResponse(
            file_path,
            filename=doc.get("receipt_name", "receipt"),
            media_type="application/octet-stream"
        )

    raise NotFoundException("Download file not found")
