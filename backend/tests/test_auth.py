import pytest
from app.utils.validators import validate_email, validate_otp, validate_name
from app.core.exceptions import ValidationException

def test_validate_email():
    assert validate_email("user@example.com") == "user@example.com"
    assert validate_email(" TEST@domain.com ") == "test@domain.com"
    
    with pytest.raises(ValidationException):
        validate_email("invalid-email")

def test_validate_otp():
    assert validate_otp("123456") == "123456"
    
    with pytest.raises(ValidationException):
        validate_otp("1234")
        
    with pytest.raises(ValidationException):
        validate_otp("abcdef")

def test_validate_name():
    assert validate_name("John Doe") == "John Doe"
    
    with pytest.raises(ValidationException):
        validate_name("Jo")  # Less than 3 chars
