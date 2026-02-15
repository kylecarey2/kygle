import sqlite3

DB_PATH = './database.db'
ITERATIONS = 15
ALPHA = .15

def calculate():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    # Get all Doc id & urls
    cur.execute("SELECT doc_id, url FROM Documents")
    url_map = {row[1]: row[0] for row in cur.fetchall()} # URL -> ID map

    doc_ids = set(url_map.values())
    N = len(doc_ids)

    if N == 0:
        print("No Documents in database")
        return

    # Create adjacency list
    out_links = {doc_id: [] for doc_id in doc_ids} # ID -> list of IDs it points to
    in_links = {doc_id: [] for doc_id in doc_ids}  # ID -> list of IDs pointing to it

    cur.execute("SELECT doc_id, target_url FROM Links")

    for src_id, target_url in cur:
        # Get target url id (if crawled) and update adjacency list
        if target_url in url_map:
            target_id = url_map[target_url]

            if src_id != target_id:
                out_links[src_id].append(target_id)
                in_links[target_id].append(src_id)

    # Pagerank
    pagerank = {doc_id: 1.0 / N for doc_id in doc_ids}

    for i in range(ITERATIONS):
        print(f"Pagerank: {i + 1}/{ITERATIONS}")
        new_pagerank = {}
        total_sink_pr = 0

        # Distribute sink nodes evenly
        for doc_id in doc_ids:
            if len(out_links[doc_id]) == 0:
                total_sink_pr += pagerank[doc_id]

        # Perform pagerank calculation
        for doc_id in doc_ids:
            # Calculate sum of pagerank of incoming node / num links of incoming
            score = 0
            for linker_id in in_links[doc_id]:
                num_outgoing = len(out_links[linker_id])
                score += pagerank[linker_id] / num_outgoing

            # Random teleport + via link + sink nodes
            rank = (ALPHA / N) + ((1 - ALPHA) * score) + ((1 - ALPHA) * (total_sink_pr / N))
            new_pagerank[doc_id] = rank
        
        pagerank = new_pagerank
    
    params = [(score, doc_id) for doc_id, score in pagerank.items()]
    cur.executemany("UPDATE Documents SET pagerank = ? WHERE doc_id = ?", params)
    conn.commit()
    conn.close()
    print("Pagerank completed")

if __name__ == '__main__':
    print('Starting PageRank calculation')
    calculate()
    print('PageRank done')
