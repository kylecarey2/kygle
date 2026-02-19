from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from search_engine import SearchEngine
from pydantic import BaseModel
from time import perf_counter
from text_processor import TextProcessor

app = FastAPI()

# Middleware for CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Update this in production to your domain(s)
    allow_methods=["GET"],
    allow_headers=["*"]
)

engine = SearchEngine()

class SearchResponse(BaseModel):
    elapsed_time: float
    total_docs: int
    count: int
    results: list

@app.get("/")
def read_root():
    return {"Status": "Working"}

@app.get("/search", response_model=SearchResponse)
def search_endpoint(query: str):
    start = perf_counter()
    results = engine.search(query)
    end = perf_counter()
    return {
        "elapsed_time": end - start,
        "total_docs": engine.number_documents,
        "count": len(results),
        "results": results
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
