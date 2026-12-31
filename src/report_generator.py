from datetime import date

def generate(topic: str, summary: str, analysis: dict, sources: list[dict]) -> str:
    urls = {s["id"]: s["url"] for s in sources}
    def cited(key):
        lines = [f"- {x['text']} " + " ".join(f"[[{i}]](<{urls[i]}>)" for i in x["sources"])
                 for x in analysis[key]]
        return "\n".join(lines) or "- None identified in the collected sources."
    def plain(key):
        return "\n".join(f"- {x}" for x in analysis[key]) or "- None identified."
    refs = "\n".join(
        f"{s['id']}. **{s['title']}**  \n   <{s['url']}>  \n   {s['domain']}, published: {s['published']}, "
        f"relevance: {s['score']:.2f}  \n   Summary: {s['summary']}" for s in sources)
    analysis_md = "\n\n".join(f"### {k.title()}\n{cited(k)}" for k in
                              ("observations", "trends", "similarities", "differences", "contradictions"))
    sections = [
        ("Research Topic", topic),
        ("Executive Summary", summary),
        ("Introduction", analysis["introduction"]),
        ("Research Overview", f"{analysis['overview']}\n\n{len(sources)} sources, retrieved {date.today()}."),
        ("Research Findings", cited("findings")),
        ("Important Key Points", f"### Facts\n{cited('facts')}\n\n### Key concepts\n{plain('concepts')}"),
        ("Analysis and Insights", f"{analysis_md}\n\n### AI interpretation (not a source fact)\n{plain('interpretations')}"),
        ("Conclusion", analysis["conclusion"]),
        ("References and Sources", refs),
    ]
    body = "\n\n".join(f"## {n}. {title}\n\n{text}" for n, (title, text) in enumerate(sections, 2))
    note = ("*Limitations: based on search-result snippets, not full pages. "
            "AI output can be wrong; check important claims at the linked sources.*")
    return f"# 1. Research Report: {topic}\n\n{body}\n\n{note}\n"
