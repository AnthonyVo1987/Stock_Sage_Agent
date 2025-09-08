import asyncio
from src.agent import StockMarketAgent

async def cli():
    agent = StockMarketAgent()
    while True:
        query = input("Ask a financial question (or type 'exit' to quit): ")
        if query.lower() == "exit":
            break
        response = agent.run(query)
        print(response)

if __name__ == "__main__":
    asyncio.run(cli())
