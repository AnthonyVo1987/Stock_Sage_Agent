import pytest
from src.services.polygon_service import PolygonService

def test_polygon_service_initialization():
    service = PolygonService()
    assert service is not None

def test_get_market_status():
    service = PolygonService()
    status = service.get_market_status()
    assert isinstance(status, dict)

def test_get_ticker_details():
    service = PolygonService()
    details = service.get_ticker_details("AAPL")
    assert isinstance(details, dict)

def test_get_aggregates():
    service = PolygonService()
    aggregates = service.get_aggregates("AAPL")
    assert isinstance(aggregates, dict)
