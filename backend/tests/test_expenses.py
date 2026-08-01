import pytest
from app.services.expense_service import parse_month_name

def test_parse_month_name():
    assert parse_month_name("2026-08-15") in ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
    assert parse_month_name("January") == "January"
