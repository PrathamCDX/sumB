"""Fetch and extract useful content from an HTML web page."""

from typing import Any

import httpx
from bs4 import BeautifulSoup


async def extract_web_page(url: str) -> dict[str, Any]:
    """Fetch a web page and return its title, visible text, and links.

    Raises ``httpx.HTTPError`` if the request fails or the page returns an
    unsuccessful HTTP status.
    """
    async with httpx.AsyncClient(
        follow_redirects=True,
        timeout=httpx.Timeout(15.0),
        headers={"User-Agent": "Mozilla/5.0 (compatible; WebPageExtractor/1.0)"},
    ) as client:
        response = await client.get(url)
        response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    for element in soup(["script", "style", "noscript", "template"]):
        element.decompose()

    title = soup.title.get_text(" ", strip=True) if soup.title else None
    text = " ".join(soup.stripped_strings)
    links = [
        {"text": link.get_text(" ", strip=True), "href": link["href"]}
        for link in soup.find_all("a", href=True)
    ]

    return {"url": str(response.url), "title": title, "text": text, "links": links}
