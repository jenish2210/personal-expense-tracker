from typing import Any, Optional

class AppException(Exception):
    def __init__(self, message: str, status_code: int = 400, data: Optional[Any] = None):
        self.message = message
        self.status_code = status_code
        self.data = data
        super().__init__(self.message)

class UnauthorizedException(AppException):
    def __init__(self, message: str = "Unauthorized access"):
        super().__init__(message=message, status_code=401)

class ForbiddenException(AppException):
    def __init__(self, message: str = "Permission denied"):
        super().__init__(message=message, status_code=403)

class NotFoundException(AppException):
    def __init__(self, message: str = "Resource not found"):
        super().__init__(message=message, status_code=404)

class ValidationException(AppException):
    def __init__(self, message: str = "Validation error", data: Optional[Any] = None):
        super().__init__(message=message, status_code=422, data=data)

class RateLimitException(AppException):
    def __init__(self, message: str = "Too many requests. Please wait."):
        super().__init__(message=message, status_code=429)
