from urllib.parse import urlsplit
import requests
from utils.helpers import ResearchError, normalize_url

API = "https://api.tavily.com/search"
TRUSTED = (".gov", ".edu", ".ac.uk", "who.int", "nature.com", "nih.gov", "ieee.org", "arxiv.org", "oecd.org")

def search(topic: str, api_key: str, max_results: int = 8) -> list[dict]:
    if not api_key:
        raise ResearchError("TAVILY_API_KEY is missing. Add it to your .env file.")
    try:
        r = requests.post(API, timeout=30, headers={"Authorization": f"Bearer {api_key}"},
                          json={"query": topic, "max_results": max_results, "search_depth": "advanced"})
        r.raise_for_status()
        results = r.json().get("results", [])
    except requests.Timeout:
        raise ResearchError("Search timed out. Try again.")
    except requests.HTTPError:
        hints = {401: "Check your Tavily API key.", 429: "Rate limit reached.", 432: "Plan limit reached."}
        raise ResearchError(f"Search failed (HTTP {r.status_code}). {hints.get(r.status_code, '')}")
    except (requests.RequestException, ValueError):
        raise ResearchError("Could not reach the search service. Check your internet.")
    return parse_results(results)

def parse_results(results: list) -> list[dict]:
    seen, sources = set(), []
    for item in results:
        url = (item.get("url") or "").strip()
        parts = urlsplit(url)
        if parts.scheme not in ("http", "https") or not parts.netloc or any(c in url for c in " <>"):
            continue
        key = normalize_url(url)
        if key in seen:
            continue
        seen.add(key)
        host = parts.netloc.lower()
        sources.append({
            "title": item.get("title") or host, "url": url, "domain": host,
            "content": item.get("content") or "", "score": float(item.get("score") or 0),
            "published": item.get("published_date") or "not available",
            "trusted": host.endswith(TRUSTED),
        })
    return sources
