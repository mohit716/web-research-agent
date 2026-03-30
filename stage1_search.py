from ddgs import DDGS

def search_top_url(query):
    with DDGS() as ddgs:
        results = list(ddgs.text(query, max_results=5))
    
    if not results:
        raise RuntimeError("No results found")
    
    top = results[0]
    return top["title"], top["href"]

# test it
title, url = search_top_url("how to use asyncio in Python")
print("Title:", title)
print("URL:", url)
