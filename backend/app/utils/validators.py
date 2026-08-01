import re
from bson import ObjectId
from fastapi import UploadFile
from app.core.exceptions import ValidationException

ALLOWED_EXTENSIONS = {"jpg", "jpeg", "png", "pdf"}
ALLOWED_MIME_TYPES = {
    "image/jpeg",
    "image/jpg",
    "image/png",
    "application/pdf"
}
MAX_FILE_SIZE_BYTES = 10 * 1024 * 1024  # 10MB

VALID_MONTHS = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December"
]

def validate_object_id(id_str: str) -> ObjectId:
    if not ObjectId.is_valid(id_str):
        raise ValidationException("Invalid ID format")
    return ObjectId(id_str)

def validate_email(email: str) -> str:
    email_regex = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    if not re.match(email_regex, email.strip()):
        raise ValidationException("Invalid email address format")
    return email.strip().lower()

def validate_name(name: str) -> str:
    cleaned = name.strip()
    if len(cleaned) < 3 or len(cleaned) > 50:
        raise ValidationException("Name must be between 3 and 50 characters")
    return cleaned

def validate_otp(otp: str) -> str:
    if not re.match(r"^\d{6}$", otp.strip()):
        raise ValidationException("OTP must be exactly 6 digits")
    return otp.strip()

def validate_month(month: str) -> str:
    if month not in VALID_MONTHS:
        raise ValidationException(f"Invalid month. Must be one of: {', '.join(VALID_MONTHS)}")
    return month

async def validate_receipt_file(file: UploadFile) -> None:
    if not file or not file.filename:
        raise ValidationException("Receipt file is required")
        
    filename = file.filename
    ext = filename.rsplit(".", 1)[-1].lower() if "." in filename else ""
    
    if ext not in ALLOWED_EXTENSIONS:
        raise ValidationException(
            f"Invalid file extension '.{ext}'. Allowed extensions: {', '.join(ALLOWED_EXTENSIONS)}"
        )
        
    if file.content_type and file.content_type.lower() not in ALLOWED_MIME_TYPES:
        raise ValidationException(
            f"Invalid MIME type '{file.content_type}'. Allowed types: JPEG, PNG, PDF"
        )
        
    # Read first chunk / size check
    file.file.seek(0, 2)
    file_size = file.file.tell()
    file.file.seek(0)
    
    if file_size > MAX_FILE_SIZE_BYTES:
        raise ValidationException("Receipt file size exceeds maximum limit of 10MB")
