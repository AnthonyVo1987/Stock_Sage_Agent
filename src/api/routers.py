from fastapi import APIRouter
from src.agent import StockMarketAgent
from src.api.models import ChatRequest, ChatResponse
from src.services.polygon_service import PolygonService

stock_router = APIRouter()
chat_router = APIRouter()

polygon_service = PolygonService()
agent = StockMarketAgent()

@stock_router.get("/market-status")
def get_market_status():
    return polygon_service.get_market_status()

@stock_router.get("/ticker-details/{ticker}")
def get_ticker_details(ticker: str):
    return polygon_service.get_ticker_details(ticker)

@stock_router.get("/aggregates/{ticker}")
def get_aggregates(ticker: str):
    return polygon_service.get_aggregates(ticker)

@chat_router.post("/", response_model=ChatResponse)
def chat(request: ChatRequest):
    response = agent.run(request.query)
    return ChatResponse(response=response)
