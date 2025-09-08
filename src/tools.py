from openai import tool
from src.services.polygon_service import PolygonService

polygon_service = PolygonService()

@tool
def get_market_status():
    """Gets the current market status."""
    return polygon_service.get_market_status()

@tool
def get_ticker_details(ticker: str):
    """Gets details for a specific ticker."""
    return polygon_service.get_ticker_details(ticker)

@tool
def get_aggregates(ticker: str):
    """Gets aggregate data for a ticker."""
    return polygon_service.get_aggregates(ticker)
