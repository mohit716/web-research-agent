# Web Research Agent

An AI agent that takes a search query, scrapes the top web result, and returns a structured implementation guide as a downloadable PDF.

## What it does

1. Searches DuckDuckGo for the query
2. Scrapes the top result using BeautifulSoup
3. Sends the content to Claude API with a custom prompt
4. Returns a formatted PDF with step-by-step implementation guide

## Tech Stack

- `ddgs` — web search
- `requests` + `beautifulsoup4` — scraping
- `anthropic` — LLM analysis
- `reportlab` — PDF generation
- `fastapi` — REST API

## Setup
```bash
git clone https://github.com/mohit716/web-research-agent.git
cd web-research-agent

python -m venv venv
source venv/Scripts/activate  # Windows
pip install -r requirements.txt
```

Add your Anthropic API key to a `.env` file:
```
ANTHROPIC_API_KEY=sk-ant-...
```

## Run
```bash
uvicorn app:app --reload
```

## Usage

### Option 1: Browser (easiest)
Open the live app:
👉 https://web-research-agent-production-c46d.up.railway.app

Type your query and click Generate PDF.

### Option 2: curl
```bash
curl -X POST "https://web-research-agent-production-c46d.up.railway.app/research" \
     -H "Content-Type: application/json" \
     -d '{"query": "how to use FastAPI in Python"}' \
     --output result.pdf
```
