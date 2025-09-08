import pytest
from src.utils import format_report

def test_format_report():
    data = {"name": "Apple Inc.", "market_cap": 3000000000000}
    report = format_report(data)
    assert "**Name:** Apple Inc." in report
    assert "**Market Cap:** 3000000000000" in report
