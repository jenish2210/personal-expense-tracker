from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional

class Settings(BaseSettings):
    PROJECT_NAME: str = "Personal Expense Tracker"
    API_V1_STR: str = "/api/v1"

    # Database Settings
    MONGODB_URL: str = "mongodb+srv://jenisonjenish22_db_user:dESm5fcF6QxJqmlM@expense-tracker.ocgxzin.mongodb.net"
    DATABASE_NAME: str = "expense_tracker_db"

    # Redis Settings
    REDIS_HOST: str = "localhost"
    REDIS_PORT: int = 6379

    # JWT Settings
    JWT_SECRET: str = "super_secret_jwt_key_change_in_production_32bytes_min"
    JWT_ALGORITHM: str = "HS256"
    JWT_EXPIRE_SECONDS: int = 86400  # 24 Hours

    # SMTP Settings
    SMTP_HOST: str = "smtp.gmail.com"
    SMTP_PORT: int = 587
    SMTP_EMAIL: str = "jenisonjenish22@gmail.com"
    SMTP_PASSWORD: str = "igsfmhzkucrkoowg"

    # Google Drive Settings
    GOOGLE_DRIVE_FOLDER_ID: Optional[str] = "1GahrUXC2XY0nlSD19R5r8UuuS8Ls2Kcy"
    GOOGLE_SERVICE_ACCOUNT_JSON: Optional[str] = None

    # CORS
    BACKEND_CORS_ORIGINS: list[str] = ["http://localhost:3000", "http://localhost:5173", "http://127.0.0.1:5173"]

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

settings = Settings()
