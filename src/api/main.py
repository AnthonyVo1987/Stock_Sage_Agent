from fastapi import FastAPI
from src.api.routers import stock_router, chat_router

app = FastAPI()

app.include_router(stock_router, prefix="/api/v1/stock")
app.include_router(chat_router, prefix="/api/v1/chat")

@app.get("/")
def read_root():
    return {"message": "Welcome to the Financial Analysis API"}
