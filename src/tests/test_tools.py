import pytest
from src.tools import get_market_status, get_ticker_details, get_aggregates

def test_get_market_status():
    status = get_market_status()
    assert isinstance(status, dict)

def test_get_ticker_details():
    details = get_ticker_details("AAPL")
    assert isinstance(details, dict)

def test_get_aggregates():
    aggregates = get_aggregates("AAPL")
    assert isinstance(aggregates, dict)
