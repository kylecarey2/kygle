import math
from collections import defaultdict
from database import Database
from text_processor import TextProcessor
import config

class SearchEngine:
    def __init__(self):
        self.db = Database(config.DATABASE_URL)
        self.processor = TextProcessor()
        
        # BM25 constants
        self.number_documents = self.db.total_docs
        self.k = config.BM25_K
        self.b = config.BM25_B

    def calculate_url_score(self, url: str, query_tokens: set):
        if not url:
            return 0.0
        
        # Clean url
        clean = url.replace("https://", "").replace("http://", "").replace("www.", "")
        
        # Depth penalty
        slash_count = clean.count('/')
        length_penalty = len(clean) * 0.01
        base_score = (config.URL_KEYWORD_BOOST_LEN_FACTOR / (config.URL_KEYWORD_BOOST_LEN_FACTOR + slash_count)) - length_penalty
        
        # Domain matching
        domain_section = clean.split('/')[0]
        core_domain = domain_section.split('.')[0].lower()
        
        match_bonus = 0.0
        
        # Check if the domain name itself is part of the user's search
        if core_domain in query_tokens:
            if slash_count == 0 or (slash_count == 1 and clean.endswith('/')):
                match_bonus = 50.0  # top level domain
            elif slash_count == 1:
                match_bonus = 10.0  # page off top level
            else:
                match_bonus = 2.0
        
        return base_score + match_bonus
    
    def calculate_title_score(self, title: str, query_tokens: set):
        if not title:
            return 0.0
        
        t_tokens = self.processor.tokenize(title)
        if not t_tokens:
            return 0.0

        matches = sum(1 for t in t_tokens if t in query_tokens)
        return matches / len(t_tokens) if matches else 0.0

    def search(self, query: str):
        # Tokenize Query
        tokens_list = self.processor.tokenize(query)
        if not tokens_list:
            return []
        
        tokens_set = set(tokens_list)

        # Convert tokens to ids
        term_map = self.db.get_term_ids(tokens_list)
        valid_tokens = [t for t in tokens_list if t in term_map]
        valid_term_ids = [term_map[t] for t in valid_tokens]
        
        if not valid_term_ids: return []

        # Get candidate urls
        candidate_ids = self.db.get_intersection_candidates(valid_term_ids, limit=config.INTERSECTION_CANDIDATES_LIMIT)
        if not candidate_ids:
            return []

        # Batch Fetch Data
        doc_meta, doc_term_freqs = self.db.fetch_candidate_data(candidate_ids, valid_term_ids)

        # Pre-calculate IDF
        idfs = {}
        for token in valid_tokens:
            tid = term_map[token]
            doc_freq = self.db.get_global_doc_freq(tid)
            if doc_freq > 0:
                idfs[token] = math.log(1 + (self.db.total_docs - doc_freq + 0.5) / (doc_freq + 0.5))
            else:
                idfs[token] = 0

        # Score BM25, url, pagerank
        candidates = []
        
        # Track max values for normalization (Pass 1)
        max_bm25 = 0.0
        max_pr = 0.0
        max_url = 0.0

        for doc_id in candidate_ids:
            meta = doc_meta.get(doc_id)
            if not meta: continue
            
            # BM25 Calculation
            bm25_score = 0.0
            doc_len = meta['len']
            
            for token in valid_tokens:
                term_id = term_map[token]
                tf = doc_term_freqs.get(doc_id, {}).get(term_id, 0)
                if tf == 0: continue

                # URL Keyword Boost
                if token in meta['url'].lower():
                    bm25_score += config.URL_KEYWORD_BOOST_BASE - math.log(len(meta['url']) * 5)

                idf = idfs[token]
                numerator = tf * (self.k + 1)
                denominator = (tf + self.k) * (1 - self.b + (self.b * (doc_len / self.db.avg_dl)))
                bm25_score += idf * (numerator / denominator)

            # PageRank Calculation
            pr_val = meta.get('pr') or 0.0000001
            log_pr = math.log(pr_val * config.PAGERANK_LOG_SCALE_FACTOR)

            # URL Score
            url_score = self.calculate_url_score(meta['url'], tokens_set)

            # Update Maxes
            if bm25_score > max_bm25: max_bm25 = bm25_score
            if log_pr > max_pr: max_pr = log_pr
            if url_score > max_url: max_url = url_score

            # Store for Pass 2
            candidates.append({
                'id': doc_id,
                'bm25': bm25_score,
                'pr': log_pr,
                'url_score': url_score,
                'meta': meta
            })

        # Avoid division by zero
        max_bm25 = max_bm25 if max_bm25 > 0 else 1
        max_pr = max_pr if max_pr > 0 else 1
        max_url = max_url if max_url > 0 else 1

        # Sort to find rough top 500 (without title scoring taken into account)
        for c in candidates:
            c['rough_score'] = (c['bm25']/max_bm25 * 0.55) + (c['pr']/max_pr * 0.25) + (c['url_score']/max_url * 0.2)
        
        candidates.sort(key=lambda x: x['rough_score'], reverse=True)
        top_candidates = candidates[:config.ROUGH_TOP_CANDIDATES_FOR_TITLE_SCORING] 

        # Include title scoring now
        final_results = []
        max_title = 0.0

        # Calculate Title Scores
        for c in top_candidates:
            t_score = self.calculate_title_score(c['meta']['title'], tokens_set)
            c['title_score'] = t_score
            if t_score > max_title: max_title = t_score

        max_title = max_title if max_title > 0 else 1

        # Final ranking
        for c in top_candidates:
            s1 = c['bm25'] / max_bm25
            s2 = c['pr'] / max_pr
            s3 = c['url_score'] / max_url
            s4 = c['title_score'] / max_title

            final_score = (s1 * config.WEIGHT_BM25 + s2 * config.WEIGHT_PAGERANK + s3 * config.WEIGHT_URL_SCORE + s4 * config.WEIGHT_TITLE_SCORE) / (config.WEIGHT_BM25 + config.WEIGHT_PAGERANK + config.WEIGHT_URL_SCORE + config.WEIGHT_TITLE_SCORE)
            
            final_results.append({
                "url": c['meta']['url'],
                "title": c['meta']['title'],
                "score": final_score
            })

        # Final sort
        final_results.sort(key=lambda x: x['score'], reverse=True)
        
        for i, res in enumerate(final_results):
            res['ranking'] = i + 1

        return final_results
