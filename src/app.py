import time
from fastapi import FastAPI, HTTPException
from src.schemas import QueryRequest, QueryResponse
from src.llm_client import ask_gemini
from src.rag import search_policies

app = FastAPI(title="AI Skills Lab")

RATE_LIMIT = 3
WINDOW_SECONDS = 60
user_requests: dict[str, list[float]] = {}

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.post("/ask", response_model=QueryResponse)
def ask_question(req: QueryRequest):
    if not req.question.strip():
        raise HTTPException(status_code=400, detail="Question cannot be empty.")

    now = time.time()
    recent = [t for t in user_requests.get(req.user_id, []) if now - t < WINDOW_SECONDS]
    if len(recent) >= RATE_LIMIT:
        raise HTTPException(status_code=429, detail="Rate limit exceeded. Try again in a minute.")
    recent.append(now)
    user_requests[req.user_id] = recent

    try:
        matches = search_policies(req.question, top_k=req.top_k)
        return ask_gemini(req.question, context=matches)
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"AI service error: {e}")