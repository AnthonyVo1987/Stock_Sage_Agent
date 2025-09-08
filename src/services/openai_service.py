from openai import OpenAI
from src.config import OPENAI_API_KEY

class OpenAIService:
    def __init__(self):
        self.client = OpenAI(api_key=OPENAI_API_KEY)

    def get_completion(self, prompt: str) -> str:
        response = self.client.completions.create(
            model="text-davinci-003",
            prompt=prompt,
            max_tokens=150,
        )
        return response.choices[0].text.strip()
