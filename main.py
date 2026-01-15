from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from search_engine import SearchEngine
from pydantic import BaseModel

app = FastAPI()

# Middleware for React
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

engine = SearchEngine()

class SearchResponse(BaseModel):
    count: int
    results: list

@app.get("/")
def read_root():
    return {"Status": "Working"}

@app.get("/search", response_model=SearchResponse)
def search_endpoint(query: str):
    results = engine.search(query)
    return {
        "count": len(results),
        "results": results
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
