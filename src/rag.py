import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai
import chromadb

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
EMBED_MODEL = "gemini-embedding-001"

chroma_client = chromadb.PersistentClient(path="chroma_db")
collection = chroma_client.get_or_create_collection(name="company_policies")


def get_embedding(text: str) -> list[float]:
    response = client.models.embed_content(
        model=EMBED_MODEL,
        contents=text,
    )
    return response.embeddings[0].values


def index_policies(filepath: str = "data/policies.txt") -> int:
    lines = Path(filepath).read_text(encoding="utf-8").splitlines()
    chunks = [line.strip() for line in lines if line.strip()]
    if not chunks:
        return 0

    ids = [f"policy_{i}" for i in range(len(chunks))]
    embeddings = [get_embedding(chunk) for chunk in chunks]

    collection.upsert(
        ids=ids,
        documents=chunks,
        embeddings=embeddings,
    )
    return len(chunks)


def search_policies(question: str, top_k: int = 2) -> list[str]:
    count = collection.count()
    if count == 0:
        return []

    query_vector = get_embedding(question)
    results = collection.query(
        query_embeddings=[query_vector],
        n_results=min(top_k, count),
    )
    return results["documents"][0]


if __name__ == "__main__":
    saved = index_policies()
    print(f"Indexed {saved} policy lines into chroma_db/")

    test_question = "Can I get my money back?"
    matches = search_policies(test_question, top_k=2)
    print(f"\nMatches for: '{test_question}'")
    for i, match in enumerate(matches, start=1):
        print(f"{i}. {match}")