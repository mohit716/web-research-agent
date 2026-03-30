from ddgs import DDGS

def search_top_url(query):
    with DDGS() as ddgs:
        results = list(ddgs.text(query, max_results=5))

    if not results:
        raise RuntimeError("No results found")

    return [(r["title"], r["href"]) for r in results]
