import pytest
from src.agent import StockMarketAgent

def test_agent_initialization():
    agent = StockMarketAgent()
    assert agent is not None

def test_agent_run():
    agent = StockMarketAgent()
    response = agent.run("What is the price of Apple?")
    assert isinstance(response, str)
