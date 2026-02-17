# Search Engine

A full-stack search engine application with a FastAPI backend and React TypeScript frontend. This project implements modern search algorithms including BM25 ranking, PageRank scoring, and text processing to provide fast, relevant search results.

## Project Structure

```
├── backend/                 # FastAPI search engine backend
│   ├── main.py             # FastAPI application entry point
│   ├── search_engine.py    # Core search engine with BM25 & PageRank
│   ├── text_processor.py   # Text tokenization and processing
│   ├── pagerank.py         # PageRank algorithm implementation
│   ├── database.py         # SQLite database interface
│   ├── config.py           # Configuration constants
│   └── requirements.txt    # Python dependencies
│
└── frontend/               # React TypeScript frontend
    ├── src/
    │   ├── main.tsx        # React application entry point
    │   ├── index.css       # Global styles
    │   ├── components/     # Reusable React components
    │   │   ├── SearchBar.tsx
    │   │   ├── ResultCard.tsx
    │   │   ├── Pagination.tsx
    │   │   ├── HeaderSearch.tsx
    │   │   ├── Footer.tsx
    │   │   └── Loader.tsx
    │   └── pages/          # Page components
    │       ├── StartPage.tsx
    │       ├── SearchResults.tsx
    │       ├── About.tsx
    │       ├── WhatToSearch.tsx
    │       └── NotFound.tsx
    ├── package.json        # Node.js dependencies and scripts
    ├── tsconfig.json       # TypeScript configuration
    ├── vite.config.ts      # Vite bundler configuration
    └── eslint.config.js    # ESLint configuration
```

## Features

- **BM25 Ranking**: Implements the BM25 algorithm for relevance scoring
- **PageRank Scoring**: Incorporates PageRank to determine page importance
- **Fast Search**: SQLite with memory-mapped files for high-performance queries
- **URL & Title Scoring**: Special weighting for domain and title matches
- **Responsive UI**: Modern React frontend with Tailwind CSS styling
- **Type-Safe**: Full TypeScript implementation in frontend
- **Pagination**: Search results are paginated for better UX

## Technology Stack

### Backend
- **Framework**: FastAPI
- **Server**: Uvicorn
- **Database**: SQLite3
- **Text Processing**: pystemmer (Porter Stemmer)
- **Language**: Python 3

### Frontend
- **Framework**: React 19
- **Language**: TypeScript
- **Styling**: Tailwind CSS
- **Build Tool**: Vite
- **HTTP Client**: Axios
- **Router**: React Router 7
- **Linter**: ESLint

## Installation

### Prerequisites
- Python 3.8+ (for backend)
- Node.js 16+ (for frontend)
- npm or yarn (for frontend package management)

### Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Frontend Setup

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install Node.js dependencies:
   ```bash
   npm install
   ```

## Running the Application

### Start the Backend Server

```bash
cd backend
source venv/bin/activate  # On Windows: venv\Scripts\activate
python main.py
```

The API will be available at `http://localhost:8000`

### Start the Frontend Development Server

In a separate terminal:

```bash
cd frontend
npm run dev
```

The frontend will be available at `http://localhost:5173`

### Production Build

**Frontend:**
```bash
cd frontend
npm run build
```

This creates an optimized production build in the `dist/` directory.

## API Endpoints

### `GET /`
Returns the health status of the API.

**Response:**
```json
{
  "Status": "Working"
}
```

### `GET /search?query=<search_query>`
Performs a search and returns ranked results.

**Parameters:**
- `query` (string, required): The search query

**Response:**
```json
{
  "elapsed_time": 0.045,
  "total_docs": 1500,
  "count": 10,
  "results": [
    {
      "title": "Result Title",
      "url": "https://example.com",
      "snippet": "Relevant excerpt from the page...",
      "score": 24.5
    }
  ]
}
```

## Configuration

Backend configuration is managed in [backend/config.py](backend/config.py):

- `BM25_K`: BM25 k parameter (default: 1.2) - controls term frequency saturation
- `BM25_B`: BM25 b parameter (default: 0.75) - controls length normalization
- `URL_KEYWORD_BOOST_LEN_FACTOR`: Factor for URL keyword weighting

## How It Works

### Search Algorithm

1. **Text Processing**: Query is tokenized and stemmed using Porter Stemmer
2. **Term Lookup**: Terms are looked up in the database index
3. **BM25 Scoring**: Documents are ranked using the BM25 algorithm considering:
   - Term frequency in documents
   - Inverse document frequency
   - Document length normalization
4. **PageRank Boost**: Results are re-ranked considering PageRank scores
5. **Title & URL Scoring**: Additional boost for matches in titles and domain names
6. **Result Compilation**: Top results are formatted with snippets and metadata

### Database Structure

The SQLite database contains:
- **Terms**: Indexed terms with unique IDs
- **Documents**: Web pages with metadata (title, URL, length)
- **Postings**: Inverted index mapping terms to documents with term frequency
- **PageRank**: Pre-computed PageRank scores for each document

## License

This project is licensed under the MIT License

## Future Improvements

- [ ] Implement caching layer for frequent queries
- [ ] Support for advanced query syntax (boolean operators, phrases)
- [ ] ML-based query expansion and spell correction
- [ ] Add ability to tweak ranking weights client side

## Support

For issues, questions, or suggestions, please open an issue on the repository.
