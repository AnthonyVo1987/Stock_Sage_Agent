import requests
from src.config import POLYGON_API_KEY

class PolygonService:
    def __init__(self):
        self.base_url = "https://api.polygon.io"
        self.api_key = POLYGON_API_KEY

    def get_market_status(self):
        url = f"{self.base_url}/v1/marketstatus/now?apiKey={self.api_key}"
        response = requests.get(url)
        return response.json()

    def get_ticker_details(self, ticker: str):
        url = f"{self.base_url}/v3/reference/tickers/{ticker}?apiKey={self.api_key}"
        response = requests.get(url)
        return response.json()

    def get_aggregates(self, ticker: str):
        url = f"{self.base_url}/v2/aggs/ticker/{ticker}/prev?apiKey={self.api_key}"
        response = requests.get(url)
        return response.json()
