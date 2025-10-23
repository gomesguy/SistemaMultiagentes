# wikipedia_tool.py
from typing import Optional
import httpx

WIKI_API = "https://pt.wikipedia.org/w/api.php"

class WikipediaTool:
    """Tool simples para buscar extratos da Wikipédia (pt)."""

    async def fetch_extract(self, title: str, limit: int = 1) -> Optional[str]:
        params = {
            "action": "query",
            "prop": "extracts",
            "exlimit": str(limit),
            "explaintext": "1",
            "titles": title,
            "format": "json",
            "utf8": "1",
            "redirects": "1"
        }
        async with httpx.AsyncClient(timeout=20.0) as client:
            r = await client.get(WIKI_API, params=params)
            r.raise_for_status()
            data = r.json()
        pages = data.get("query", {}).get("pages", {})
        # pega primeiro extract disponível
        for p in pages.values():
            extract = p.get("extract")
            if extract:
                return extract
        return None
