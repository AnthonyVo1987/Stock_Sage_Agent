import pytest
from src.services.openai_service import OpenAIService

def test_openai_service_initialization():
    service = OpenAIService()
    assert service is not None

def test_get_completion():
    service = OpenAIService()
    completion = service.get_completion("What is the capital of France?")
    assert "Paris" in completion
