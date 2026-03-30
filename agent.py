import uuid
from dotenv import load_dotenv
from stage1_search import search_top_url
from stage2_scrape import scrape_url
from stage3_llm import analyze
from stage4_pdf import build_pdf

load_dotenv()

def run_agent(query):
    print("\n[1/4] Searching...")
    results = search_top_url(query)

    print("\n[2/4] Scraping...")
    scraped = None
    url = None
    for title, href in results:
        try:
            scraped = scrape_url(href)
            url = href
            print(f"      Scraped: {url}")
            break
        except Exception as e:
            print(f"      Skipping {href} — {e}")

    if not scraped:
        raise RuntimeError("All URLs failed to scrape")

    print("\n[3/4] Analyzing with Claude...")
    guide = analyze(query, scraped)
    print(f"      Got {len(guide)} chars back")

    print("\n[4/4] Building PDF...")
    filename = f"output_{uuid.uuid4().hex}.pdf"
    build_pdf(query, guide, url, output_path=filename)

    print("\nDone. Open output.pdf")
    return filename
