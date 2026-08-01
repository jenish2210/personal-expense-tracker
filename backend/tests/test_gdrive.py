import pytest
from app.services.gdrive_service import gdrive_service

def test_gdrive_fallback_dir():
    assert gdrive_service is not None
