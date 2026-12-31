import re
from utils.helpers import safe_text

INJECTION = re.compile(r"(ignore|disregard|forget)\b.{0,30}\b(instructions|prompts?)|system prompt|you are now", re.I)

def clean(text: str, limit: int = 1500) -> str:
    sentences = re.split(r"(?<=[.!?])\s+", safe_text(text))
    return " ".join(s for s in sentences if not INJECTION.search(s))[:limit]

def process(sources: list[dict], min_score: float = 0.3) -> list[dict]:
    """Clean, drop weak results, rank (trusted domains get a small bonus), number."""
    readable = []
    for s in sources:
        content = clean(s["content"])
        if len(content) >= 60:
            title = " ".join(re.sub(r"[\[\]*_`#|]", "", safe_text(s["title"])).split())
            readable.append({**s, "content": content, "title": title})
    # If every score is low, keep the readable results instead of returning nothing
    kept = [s for s in readable if s["score"] >= min_score] or readable
    kept.sort(key=lambda s: s["score"] + (0.1 if s["trusted"] else 0), reverse=True)
    return [{**s, "id": i} for i, s in enumerate(kept, 1)]
