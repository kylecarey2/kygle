import sqlite3
import struct
from collections import defaultdict

class Database:
    def __init__(self, db_path: str):
        self.connection = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True, check_same_thread=False)
        self.connection.row_factory = sqlite3.Row
        
        self.connection.execute("PRAGMA mmap_size=8589934592;") # map 8gb in RAM
        self.connection.execute("PRAGMA journal_mode=WAL;")
        
        # Cache global stats
        self.total_docs = self._get_total_docs()
        self.avg_dl = self._get_avg_doc_length()

    def _get_total_docs(self):
        return self.connection.execute("SELECT COUNT(*) FROM Documents").fetchone()[0]

    def _get_avg_doc_length(self):
        return self.connection.execute("SELECT AVG(doc_length) FROM Documents").fetchone()[0] or 0

    def get_term_ids(self, tokens: list[str]):
        if not tokens:
            return {}
        
        placeholders = ','.join('?' * len(tokens))
        cur = self.connection.execute(f"SELECT term, term_id FROM Terms WHERE term IN ({placeholders})", tokens)
        
        return {row['term']: row['term_id'] for row in cur}

    def get_global_doc_freq(self, term_id: int):
        cur = self.connection.execute("SELECT COUNT(*) FROM Postings WHERE term_id = ?", (term_id,))
        return cur.fetchone()[0]

    def get_intersection_candidates(self, term_ids: list[int], limit=5000):
        """ 
        Finds the top 'limit' documents that contain ALL term_ids.
        This moves the heavy lifting from Python to C (SQLite).
        """
        if not term_ids: return []
        
        placeholders = ','.join('?' * len(term_ids))
        
        # Intersection logic in sql
        sql = f"""
            SELECT doc_id 
            FROM Postings 
            WHERE term_id IN ({placeholders})
            GROUP BY doc_id 
            HAVING COUNT(*) = ?
            LIMIT ?
        """
        params = term_ids + [len(term_ids), limit]
        
        cur = self.connection.execute(sql, params)
        
        return [row['doc_id'] for row in cur]

    def fetch_candidate_data(self, doc_ids: list[int], term_ids: list[int]):
        """ 
        Efficiently fetches Metadata AND Term Frequencies for the candidates.
        """
        if not doc_ids:
            return {}, {}

        # Fetch doc metadata
        placeholders = ','.join('?' * len(doc_ids))
        sql_docs = f"SELECT doc_id, url, title, doc_length, pagerank FROM Documents WHERE doc_id IN ({placeholders})"
        cur_docs = self.connection.execute(sql_docs, doc_ids)
        
        # Convert to dict
        doc_meta = {
            r['doc_id']: {
                'url': r['url'], 
                'title': r['title'], 
                'len': r['doc_length'], 
                'pr': r['pagerank']
            } for r in cur_docs
        }

        # Fetch Term Frequencies for these docs
        term_placeholders = ','.join('?' * len(term_ids))
        sql_freq = f"""
            SELECT doc_id, term_id, frequency 
            FROM Postings 
            WHERE doc_id IN ({placeholders}) 
            AND term_id IN ({term_placeholders})
        """
        cur_freq = self.connection.execute(sql_freq, doc_ids + term_ids)
        
        # doc_id -> { term_id -> frequency }
        doc_term_freqs = defaultdict(dict)
        for r in cur_freq:
            doc_term_freqs[r['doc_id']][r['term_id']] = r['frequency']

        return doc_meta, doc_term_freqs
