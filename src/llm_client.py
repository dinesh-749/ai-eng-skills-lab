import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from src.schemas import QueryResponse

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL_ID = "gemini-3.5-flash-lite"

SYSTEM_PROMPT = (
    "You are a concise technical assistant. "
    "Answer clearly in 1 to 3 sentences. "
    "If you do not know the answer, say 'I do not know' and set confidence to 0.0. "
    "Otherwise, set confidence between 0.0 and 1.0 based on how sure you are."
)

def ask_gemini(question: str) -> QueryResponse:
    response = client.models.generate_content(
        model=MODEL_ID,
        contents=question,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            temperature=0.2,
            response_mime_type="application/json",
            response_schema=QueryResponse,
        ),
    )
    return QueryResponse.model_validate_json(response.text)