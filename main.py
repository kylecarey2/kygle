from fastapi import FastAPI
from search_engine import SearchEngine
from pydantic import BaseModel

app = FastAPI()

engine = SearchEngine()

class SearchResponse(BaseModel):
    count: int
    results: list

@app.get("/")
def read_root():
    return "Hi"

@app.get("/search", response_model=SearchResponse)
def search_endpoint(query: str):
    results = engine.search(query)
    return {
        "count": len(results),
        "results": results
    }

