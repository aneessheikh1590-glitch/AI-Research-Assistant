import json
from src.summarizer import as_block
from utils.helpers import ResearchError, safe_text, check_citations

CITED = ["findings", "facts", "observations", "trends", "similarities", "differences", "contradictions"]
PROMPT = """Topic: {topic}
Analyze the sources and return ONLY JSON with these keys:
"introduction", "overview", "conclusion": strings.
"concepts", "interpretations": lists of strings (interpretations = your own inferences).
{cited}: lists of {{"text": "...", "sources": [source ids]}}.
Only list contradictions that the sources really show; otherwise use [].
{blocks}"""

def analyze(topic: str, sources: list[dict], llm) -> dict:
    prompt = PROMPT.format(topic=topic, cited=", ".join(f'"{k}"' for k in CITED),
                           blocks="\n".join(as_block(s, s["content"][:12000 // max(len(sources), 1)]) for s in sources))
    for _ in range(2):  # one retry for bad JSON
        raw = llm(prompt, json_mode=True)
        try:
            data = json.loads(raw[raw.index("{"): raw.rindex("}") + 1])
        except ValueError:
            continue
        result = parse(data, {s["id"] for s in sources})
        if result["findings"]:
            return result
    raise ResearchError("The model returned no source-backed findings. Try again or use a stronger model.")

def parse(data: dict, valid: set) -> dict:
    """Keep only claims that point to a real source id."""
    def items(key):
        value = data.get(key)
        return value if isinstance(value, list) else []
    def text(value):
        return check_citations(safe_text(value), valid)
    out = {k: text(data.get(k, "")) for k in ("introduction", "overview", "conclusion")}
    for k in ("concepts", "interpretations"):
        values = (x.get("text") or x.get("name") if isinstance(x, dict) else x for x in items(k))
        out[k] = [text(x) for x in values if isinstance(x, str)]
    for key in CITED:
        out[key] = []
        for x in items(key):
            if not isinstance(x, dict) or not isinstance(x.get("sources"), list):
                continue
            found = (str(i).lower().strip("[] ").removeprefix("source").removesuffix(".0").strip()
                     for i in x["sources"])
            ids = sorted({int(i) for i in found if i.isdecimal() and int(i) in valid})
            if ids and x.get("text"):
                out[key].append({"text": text(x["text"]), "sources": ids})
    for k in ("introduction", "overview", "conclusion"):
        out[k] = out[k] or "The model did not provide this section."
    return out
