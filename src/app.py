from fastapi import FastAPI, HTTPException
from src.schemas import QueryRequest, QueryResponse

app = FastAPI(title="AI Skills Lab")

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.post("/ask", response_model=QueryResponse)
def ask_question(req: QueryRequest):
    if not req.question.strip():
        raise HTTPException(status_code=400, detail="Question cannot be empty.")
    return QueryResponse(answer=f"Echo: {req.question}", confidence=0.95)