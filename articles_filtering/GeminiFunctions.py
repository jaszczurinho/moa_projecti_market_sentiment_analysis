from pydantic import BaseModel, Field
from google import genai
from google.genai import types
from configuration.config import settings

class Gemini:
    class MarketAnalysis(BaseModel):
        entity: str = Field(description="The primary company, ticker, or asset mentioned in the article.")
        reasoning: str = Field(description="A concise explanation of why the article is relevant or noise.")
        relevance: int = Field(description="1 if relevant, 0 if irrelevant")

    def __init__(self, model_name: str, api_key: str = settings.GEMINI_API_KEY,):
        self.client = genai.Client(api_key=api_key)
        self.model_name = model_name

    def generate_answer(self, master_prompt: str, query: str) -> str:
        response = self.client.models.generate_content(
            model=self.model_name,
            contents=query,
            config=types.GenerateContentConfig(
                system_instruction=master_prompt,
                response_mime_type="application/json",
                response_schema=self.MarketAnalysis,
                temperature=0.5
            )
        )
        return response.text