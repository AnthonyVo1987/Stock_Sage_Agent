import pytest
from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

def test_read_main():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to the Financial Analysis API"}

def test_get_market_status():
    response = client.get("/api/v1/stock/market-status")
    assert response.status_code == 200
    # Add more assertions to validate the response data

def test_get_ticker_details():
    response = client.get("/api/v1/stock/ticker-details/AAPL")
    assert response.status_code == 200
    # Add more assertions to validate the response data

def test_get_aggregates():
    response = client.get("/api/v1/stock/aggregates/AAPL")
    assert response.status_code == 200
    # Add more assertions to validate the response data

def test_chat():
    response = client.post("/api/v1/chat", json={"query": "What is the price of Apple?"})
    assert response.status_code == 200
    # Add more assertions to validate the response data
