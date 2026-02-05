from text_processor import TextProcessor
from database import Database
import math
from collections import defaultdict
# from functools import lru_cache

class SearchEngine:
    def __init__(self):
        self.db = Database("./pr.db")
        self.processor = TextProcessor()
        
        # BM25 constants
        self.number_documents = self.db.get_total_docs()
        self.avg_document_length = self.db.get_avg_doc_length()
        self.k = 1.20
        self.b = 0.75

    def calculate_url_score(self, url: str):
        if not url:
            return 0.0
        
        clean_url = url.replace("https://", "")

        slash_count = clean_url.count('/')
        length_penalty = len(clean_url) * 0.01

        depth_score = 5.0 / (5.0 + slash_count)
        return depth_score - length_penalty
    
    def calculate_title_score(self, title_tokens: list[str], query: set[str]):
        if not title_tokens:
            return 0.0

        matches = 0
        for token in title_tokens:
            if token in query:
                matches += 1

        if matches:
            return matches / len(title_tokens)
        
        return 0.0
    
    def search(self, query: str):
        # Tokenize
        tokens_list = self.processor.tokenize(query)
        if not tokens_list:
            return []
        
        tokens = set(tokens_list)

        # Fetch postings for all terms
        term_postings = {}
        all_doc_ids = set()

        for i, token in enumerate(tokens_list):
            postings = self.db.fetch_postings(token)
            term_postings[token] = postings

            # Set doc_ids or perform intersection
            ids = {p['doc_id'] for p in postings}

            if i == 0:
                all_doc_ids = ids
            else:
                all_doc_ids.intersection_update(ids)

            # No intersecting documents
            if not all_doc_ids:
                return []

        # Fetch documents
        documents = self.db.fetch_documents(list(all_doc_ids))

        # BM25
        scores = defaultdict(float) # doc_id -> score
        metadata_scores = {}

        # Track max values
        max_vals = {
            'bm25': 0.0,
            'url': 0.0,
            'title': 0.0,
            'pr': 0.0
        }

        # Pre calculate idfs
        idfs = {}
        for token in tokens_list:
            doc_freq = len(term_postings.get(token, []))
            if doc_freq > 0:
                idfs[token] = math.log(1 + (self.number_documents - doc_freq + 0.5) / (doc_freq + 0.5))
            else:
                idfs[token] = 0

        # BM25 scoring calculation
        for token in tokens_list:
            # Skip if no intersection
            idf = idfs[token]
            if idf == 0: 
                continue
            
            relevant_postings = [p for p in term_postings[token] if p['doc_id'] in all_doc_ids]

            for p in relevant_postings:
                doc_id = p['doc_id']
                term_frequency = p['frequency']
                document_length = documents[doc_id]['doc_length']
                url_str = documents[doc_id]['url']

                # Encourage results included in url
                url_lower = url_str.lower()
                if token in url_lower:
                    scores[doc_id] += 20 - math.log(len(documents[doc_id]['url']) * 5)

                # BM25 formula
                numerator = term_frequency * (self.k + 1)
                denominator = (term_frequency + self.k) * (1 - self.b + (self.b * (document_length / self.avg_document_length)))

                scores[doc_id] += idf * (numerator / denominator)


        for doc_id in all_doc_ids:
            doc = documents[doc_id]
            bm25 = scores[doc_id]

            # Update Max BM25
            if bm25 > max_vals['bm25']:
                max_vals['bm25'] = bm25

            # URL Score
            u_score = self.calculate_url_score(doc['url'])
            if u_score > max_vals['url']:
                max_vals['url'] = u_score

            # Title Score
            t_tokens = self.processor.tokenize(doc['title'].lower())
            t_score = self.calculate_title_score(t_tokens, tokens)
            if t_score > max_vals['title']:
                max_vals['title'] = t_score

            # PageRank
            pr_val = doc.get('pagerank', 0.0000001) or 0.0000001
            log_pr = math.log(pr_val * 100000)
            if log_pr > max_vals['pr']:
                max_vals['pr'] = log_pr

            # Store these for later use
            metadata_scores[doc_id] = {
                'url': u_score,
                'title': t_score,
                'pr': log_pr
            }


        final_results = []
        
        # Avoid division by zero
        max_bm25 = max_vals['bm25'] if max_vals['bm25'] > 0 else 1
        max_pr = max_vals['pr'] if max_vals['pr'] > 0 else 1
        max_url = max_vals['url'] if max_vals['url'] > 0 else 1
        max_title = max_vals['title'] if max_vals['title'] > 0 else 1

        for doc_id in all_doc_ids:
            meta = metadata_scores[doc_id]
            raw_bm25 = scores[doc_id]

            s1 = raw_bm25 / max_bm25
            s2 = meta['pr'] / max_pr
            s3 = meta['url'] / max_url
            s4 = meta['title'] / max_title

            final_score = (s1 * 0.6 + s2 * 0.3 + s3 * 0.075 + s4 * 0.1) / 4
            
            final_results.append({
                "ranking": 0, # Placeholder, set by index later
                "url": documents[doc_id]['url'],
                "title": documents[doc_id]['title'],
                "score": final_score
            })

        

        final_results.sort(key=lambda x: x['score'], reverse=True)

        for i, res in enumerate(final_results):
            res['ranking'] = i

        return final_results
