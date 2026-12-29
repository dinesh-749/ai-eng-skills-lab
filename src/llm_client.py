import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from src.schemas import QueryResponse

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL_ID = "gemini-3.5-flash-lite"

SYSTEM_PROMPT = (
    "You are a concise company policy assistant. "
    "Answer clearly in 1 to 3 sentences using ONLY the provided context. "
    "If the context does not contain the answer, say 'I do not know' and set confidence to 0.0. "
    "Otherwise, set confidence between 0.0 and 1.0 based on how well the context answers the question."
)


def ask_gemini(question: str, context: list[str] | None = None) -> QueryResponse:
    context_text = (
        "\n".join(f"- {chunk}" for chunk in context)
        if context
        else "No relevant policies found."
    )
    prompt = f"Context:\n{context_text}\n\nQuestion:\n{question}"

    response = client.models.generate_content(
        model=MODEL_ID,
        contents=prompt,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            temperature=0.2,
            response_mime_type="application/json",
            response_schema=QueryResponse,
        ),
    )
    return QueryResponse.model_validate_json(response.text)