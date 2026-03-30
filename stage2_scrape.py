import requests
from bs4 import BeautifulSoup

def scrape_url(url):
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/124.0"
    }

    response = requests.get(url, headers=headers, timeout=10)
    
    if response.status_code != 200:
        raise ValueError(f"Failed to scrape {url} — status {response.status_code}")

    soup = BeautifulSoup(response.text, "html.parser")

    for tag in soup(["script", "style", "nav", "footer", "header", "aside"]):
        tag.decompose()

    body = (
        soup.find("article") or
        soup.find("main") or
        soup.body
    )

    text = body.get_text(separator="\n")
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    clean = "\n".join(lines)

    return clean[:12000]
