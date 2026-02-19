# Kygle - Web Search Engine
A full-stack web search application that queries a 1.1 million page index using BM25, PageRank, and custom heuristics. Built with FastAPI (backend), React (frontend), and SQLite. This project was built to learn how search systems work. Data crawled with my custom built [crawler](https://github.com/kylecarey2/kygle-crawler).

# Demo
You can try Kygle yourself at: [kygle.xyz](https://kygle.xyz)


![Video demo](/public/demo.gif)

# Features
- Searching across a 1.1million page index crawled Feb 6-8, 2026
- Ranking using BM25 + PageRank + Title/URL heuristics
- Modern and reactive UI written in React
- Python backend in FastAPI

# Screenshots
![Home screen](/public/home.png)

![Results screen](/public/results.png)

![Flow chart](/public/flow-chart.png)

# How it Works
The database is populated from the crawler (you can learn about that [here](https://github.com/kylecarey2/kygle-crawler/blob/main/README.md)) which is then connected by the Python backend. FastAPI is used to expose a search endpoint to the React frontend. The React frontend can then send a request to the FastAPI search endpoint whenever a user searches.

## Ranking
A combination of the BM25 algorithm and PageRank scoring makes up the majority of the score weighting. Kygle also checks the title and the url for if it matches the query to return more relevant results. Kygle first does a "rough" ranking of the first 5,000 results based on BM25, PageRank, and URL score to narrow down to the top 500 results before the expensive title ranking.

# Tech Stack
I've mentioned it a few times already, but:
- Backend: Python
  - FastAPI/uvicorn, sqlite3, and pystemmer
- Frontend: React + Typescript + TailwindCSS
  - React Router for routing and axios for requests
- Storage: SQLite3  (inverted index + PageRank scores)

# Running Locally
For this to work, ensure that you have a database that has been populated by the crawler and you've cloned this repository. 

## Prerequisites
- Python 3.10+
- pip
- Node 22+
- npm/yarn

## Setup
Setup the backend:
```bash
cd backend
python -m venv venv
source venv/bin/activate    # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

Setup the frontend:
```bash
cd frontend
npm run install
```

## Running the Application
For the backend:
```bash
cd backend
source venv/bin/activate    # On Windows: venv\Scripts\activate
python main.py
```
The API will be available at ```http://localhost:8000```

In a separate terminal for the frontend:
```bash
cd frontend
npm run dev
```
The frontend will be available at ```http://localhost:5173```

# Future Improvements
- Server side pagination
- Advanced search
  - fuzzy search, query suggestions, phrase search, and boolean search
- Snippet generation (would require changes on crawler side too)
- Better UI
- Logging & Testing
- Faster query speed

# Acknowledgements
As previously mentioned, this project was built on top of the crawler that I built. I built this search engine as a useful application for the crawler. Therefore, this project is not as "sophisticated" as it could be (I probably would use elasticsearch or similar if I needed this to be more powerful). That said, I am super happy with how this project turned out as it is quite extensive and I learned a lot. 

# License
MIT License
