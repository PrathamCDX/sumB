"""Summarize webpage content with a model hosted by OpenRouter."""

import httpx

from config import OPENROUTER_API_KEY, OPENROUTER_API_URL, OPENROUTER_MODEL
from services.web_page_service import extract_web_page


async def summarize_webpage(url: str) -> str:
    """Fetch a webpage and return an AI-generated summary of its text."""
    if not OPENROUTER_API_KEY:
        raise RuntimeError("OPENROUTER_API_KEY is not configured")
    if not OPENROUTER_MODEL:
        raise RuntimeError("OPENROUTER_MODEL is not configured")

    page = await extract_web_page(url)
    page_text = page["text"]
    if not page_text.strip():
        raise ValueError("The webpage did not contain text to summarize")

    prompt = (
        "Summarize the following webpage clearly and accurately. "
        "Keep the main points and avoid adding information not present in the text.\n\n"
        f"Title: {page['title'] or 'Untitled'}\n"
        f"URL: {page['url']}\n\n"
        f"Webpage text:\n{page_text[:50000]}"
    )

    async with httpx.AsyncClient(timeout=httpx.Timeout(60.0)) as client:
        response = await client.post(
            OPENROUTER_API_URL,
            headers={
                "Authorization": f"Bearer {OPENROUTER_API_KEY}",
                "Content-Type": "application/json",
            },
            json={
                "model": OPENROUTER_MODEL,
                "messages": [{"role": "user", "content": prompt}],
            },
        )
        response.raise_for_status()

    result = response.json()
    try:
        summary = result["choices"][0]["message"]["content"]
    except (KeyError, IndexError, TypeError) as exc:
        raise RuntimeError("OpenRouter returned an unexpected response") from exc
    if not isinstance(summary, str) or not summary.strip():
        raise RuntimeError("OpenRouter returned an empty summary")
    return summary.strip()
