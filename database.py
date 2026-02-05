import sqlite3
import struct

class Database:
    def __init__(self, db_path: str):
        self.connection = sqlite3.connect(db_path, check_same_thread=False) #check_same_thread for FastAPI
        self.connection.row_factory = sqlite3.Row

    def get_total_docs(self):
        cur = self.connection.cursor()
        cur.execute("SELECT COUNT(*) FROM Documents")
        return cur.fetchone()[0]

    def get_avg_doc_length(self):
        cur = self.connection.cursor()
        cur.execute("SELECT AVG(doc_length) FROM Documents")
        return cur.fetchone()[0] or 0

    def fetch_postings(self, term: str):
        cursor = self.connection.cursor()

        # Get the term_id associated with the term
        cursor.execute("SELECT term_id FROM Terms WHERE term = ?", (term,))
        terms_row = cursor.fetchone()
        if not terms_row:
            return []
        term_id = terms_row['term_id']

        # Get the postings for the term_id
        cursor.execute("SELECT doc_id, frequency, positions FROM Postings WHERE term_id = ?", (term_id,))
        postings_rows = cursor.fetchall();

        results = [None] * len(postings_rows) # allocate ahead of time
        for i, posting in enumerate(postings_rows):
            # Unpack BLOB: (C++ it is an unsigned long long (size_t))
            blob = posting['positions']
            count = len(blob) // 8
            positions = struct.unpack(f'{count}Q', blob)

            results[i] = {
                'doc_id': posting['doc_id'],
                'frequency': posting['frequency'],
                'positions': positions
            }
        
        return results
    
    def fetch_documents(self, doc_ids: list[int]):
        # Empty
        if not doc_ids:
            return []

        placeholders = ','.join('?' * len(doc_ids)) # creates a dynamic amount of placeholders based off of doc_ids length
        cursor = self.connection.cursor()
        cursor.execute(f"SELECT doc_id, url, title, doc_length, pagerank FROM Documents WHERE doc_id IN ({placeholders})", doc_ids)

        # Return a dictionary instead of list
        return {document['doc_id']: dict(document) for document in cursor.fetchall()}
