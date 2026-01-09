from text_processor import TextProcessor
from database import Database

class SearchEngine:
    def __init__(self):
        self.db = Database("./database.db")
        self.processor = TextProcessor()

    def search(self, query: str):
        # Tokenize
        tokens = self.processor.tokenize(query)
        if not tokens:
            return []
        
        # Fetch postings for all terms
        term_postings = {}
        all_doc_ids = set()

        for token in tokens:
            postings = self.db.fetch_postings(token)
            term_postings[token] = postings

            # Set doc_ids or perform intersection
            ids = {p['doc_id'] for p in postings}
            if not all_doc_ids:
                all_doc_ids = ids
            else:
                all_doc_ids.intersection_update(ids)
                if all_doc_ids == set():
                    break

        # No intersection found
        if not all_doc_ids:
            return []
        
        documents = self.db.fetch_documents(list(all_doc_ids))

        results = [value for _, value in documents.items()]
        return results

