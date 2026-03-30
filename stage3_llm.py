from dotenv import load_dotenv
import anthropic

load_dotenv()

SYSTEM_PROMPT = """
You are a hands-on engineering mentor.

The user gives you a topic and some raw reference content.

Your job: produce a step-by-step, action-driven implementation guide.

Rules:
- Start immediately with Step 1. No intro paragraph.
- Every step begins with a direct action: Create, Run, Add, Open, etc.
- After the action, show the exact code for that step. Nothing partial.
- Below the code, one sentence: what this step achieves, not how Python works.
- No theory unless it explains why a step would break without it.
- End with one complete working example that uses everything built in the steps.
- The example must be the most common real-world use case for this topic.
- Use ### for steps, ``` for all code blocks.
"""

def analyze(query, scraped_text):
    client = anthropic.Anthropic()

    message = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=2000,
        system=SYSTEM_PROMPT,
        messages=[
            {
                "role": "user",
                "content": f"Topic: {query}\n\nReference content:\n{scraped_text}"
            }
        ]
    )

    result = message.content[0].text
    print(result[:2000])
    return result

# test it
from stage2_scrape import scrape_url

scraped = scrape_url("https://realpython.com/async-io-python/")
analyze("how to use asyncio in Python", scraped)
