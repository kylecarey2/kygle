import os
from pathlib import Path

# Configuration values
# BM25
BM25_K = 1.2
BM25_B = 0.75

# PageRank Constants
PAGERANK_LOG_SCALE_FACTOR = 100000.0 # Factor to scale PageRank before taking log, avoid log(0) issues

# Scoring Weights
WEIGHT_BM25 = 0.65
WEIGHT_PAGERANK = 0.3
WEIGHT_URL_SCORE = 0.15
WEIGHT_TITLE_SCORE = 0.1

# Custom Scoring Heuristics
URL_KEYWORD_BOOST_BASE = 20.0
URL_KEYWORD_BOOST_LEN_FACTOR = 5.0

# Search Limits
INTERSECTION_CANDIDATES_LIMIT = 5000
ROUGH_TOP_CANDIDATES_FOR_TITLE_SCORING = 500

# Database
DATABASE_URL = os.getenv("DATABASE_URL", str(Path(__file__).parent / "data" / "database.db"))
