import re
from urllib.parse import urlsplit, urlunsplit

class ResearchError(Exception):
    """An error whose message is safe to show the user."""

def validate_topic(topic: str) -> str:
    topic = " ".join((topic or "").split())
    if len(topic) < 3 or not any(c.isalnum() for c in topic):
        raise ResearchError("Enter a research topic of at least 3 characters.")
    if len(topic) > 300:
        raise ResearchError("Keep the topic under 300 characters.")
    return topic

def normalize_url(url: str) -> str:
    """Comparison key only; the original URL is what gets displayed."""
    p = urlsplit(url.strip())
    query = "&".join(q for q in p.query.split("&") if q and not q.startswith("utm_"))
    return urlunsplit(("https", p.netloc.lower().removeprefix("www."), p.path.rstrip("/"), query, ""))

def safe_text(text: str) -> str:
    """Strip links, images and HTML so web/LLM text cannot inject them."""
    text = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", str(text or ""))
    text = re.sub(r"</?[a-zA-Z][^<>]*>|https?://\S+|www\.\S+", "", text)
    return re.sub(r"^#+\s*", "", " ".join(text.split()))

def check_citations(text: str, valid: set) -> str:
    """Keep only real source numbers in [1] or [1, 2] markers."""
    def fix(m):
        return "".join(f"[{n}]" for n in map(int, m[1].split(",")) if n in valid)
    return re.sub(r"\[(\d+(?:\s*,\s*\d+)*)\]", fix, text).strip()

def escape_dollars(markdown: str) -> str:
    """Stop Streamlit reading $...$ as maths; leave <URLs> unchanged."""
    return re.sub(r"<[^<>\s]+>|\$", lambda m: "\\$" if m[0] == "$" else m[0], markdown)
