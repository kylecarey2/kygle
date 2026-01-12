from text_processor import TextProcessor
from database import Database
import math
from collections import defaultdict

class SearchEngine:
    def __init__(self):
        self.db = Database("./database.db")
        self.processor = TextProcessor()
        
        # BM25 constants
        self.number_documents = self.db.get_total_docs()
        self.avg_document_length = self.db.get_avg_doc_length()
        self.k = 1.20
        self.b = 0.75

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

        # BM25
        scores = defaultdict(float)

        for token in tokens:
            postings = term_postings.get(token, [])

            doc_freq = len(postings)
            if doc_freq == 0:
                continue # filterd out

            # Calculate inverse document frequency
            idf = math.log(1 + (self.number_documents - doc_freq + 0.5) / (doc_freq + 0.5))

            for p in postings:
                doc_id = p['doc_id']
                if doc_id not in all_doc_ids:
                    continue # skip if got filtered out

                term_frequency = p['frequency']
                document_length = documents[doc_id]['doc_length']

                # Encourage results included in url
                if documents[doc_id]['url'].lower().count(token):
                    scores[doc_id] += 20 - math.log(len(documents[doc_id]['url']) * 5)

                numerator = term_frequency * (self.k + 1)
                denominator = (term_frequency + self.k) * (1 - self.b + (self.b * (document_length / self.avg_document_length)))

                scores[doc_id] += idf * (numerator / denominator)

        
        ranked_documents = sorted(scores.items(), key=lambda x: x[1], reverse=True)

        results = [None] * len(all_doc_ids)
        for i, (doc_id, score) in enumerate(ranked_documents):
            doc = documents[doc_id]
            results[i] = {
                "ranking": i,
                "url": doc['url'],
                "title": doc['title'],
                "score": score
            }

        # results = [value for _, value in documents.items()]
        return results

