from pydantic import BaseModel, ValidationError

class QueryRequest(BaseModel):
    user_id: str
    question: str
    top_k: int = 3

class QueryResponse(BaseModel):
    answer: str
    confidence: float

if __name__ == "__main__":

    raw_json = '{"user_id": "u101", "question": "What is my deductible?"}'
    req = QueryRequest.model_validate_json(raw_json)

    print("Object:", req)
    print("Dict:", req.model_dump())

    bad_json = '{"user_id": "u101", "question": "Hi", "top_k": "five"}'
    try:
        QueryRequest.model_validate_json(bad_json)
    except ValidationError as e:
        print("Blocked bad input:", e.errors()[0]["msg"])