from ddgs import DDGS

def search_top_url(query):
    with DDGS() as ddgs:
        results = list(ddgs.text(query, max_results=5))
    
    print(results[0])  # look at the raw output first

search_top_url("how to use asyncio in Python")
