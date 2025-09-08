from openai import Agent
from src.tools import get_market_status, get_ticker_details, get_aggregates
from src.prompts import SYSTEM_PROMPT

class StockMarketAgent:
    def __init__(self):
        self.agent = Agent(
            tools=[get_market_status, get_ticker_details, get_aggregates],
            system_prompt=SYSTEM_PROMPT,
        )

    def run(self, query: str) -> str:
        return self.agent.run(query)
