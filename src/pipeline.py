from src import search_engine, content_processor, summarizer, research_analyzer, report_generator
from utils.helpers import ResearchError, validate_topic

def run(topic: str, cfg: dict, progress=lambda msg: None, llm=None) -> dict:
    topic = validate_topic(topic)
    llm = llm or summarizer.get_llm(cfg)
    progress("Searching the web")
    raw = search_engine.search(topic, cfg["tavily_key"], cfg["max_results"])
    progress("Cleaning and filtering results")
    sources = content_processor.process(raw)
    if not sources:
        raise ResearchError("No relevant sources found. Try a more specific topic.")
    progress(f"Summarizing {len(sources)} sources")
    sources, summary = summarizer.summarize(topic, sources, llm)
    progress("Identifying key points")
    analysis = research_analyzer.analyze(topic, sources, llm)
    progress("Building the report")
    report = report_generator.generate(topic, summary, analysis, sources)
    return {"summary": summary, "analysis": analysis, "sources": sources, "report": report}
