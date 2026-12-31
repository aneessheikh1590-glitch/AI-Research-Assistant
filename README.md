# AI Research Assistant (LangChain + Llama)
Takes a research topic, searches the web with Tavily, summarizes with an LLM, extracts key points and produces a structured report with source links.

## Objectives and features
Topic input and validation; web search with de-duplication and ranking; per-source and overall summaries; findings, concepts, trends, differences and contradictions; 10-section report with clickable references; Markdown download.

## Stack
Python 3.11+, Streamlit, Tavily API, LangChain, Llama via Ollama (Groq optional), requests, python-dotenv, pytest.

## Architecture and folders
    app.py                  Streamlit UI
    config/settings.py      environment settings
    src/pipeline.py         runs the steps in order
    src/search_engine.py    Tavily search
    src/content_processor.py  clean, filter, rank
    src/summarizer.py       LLM connection and summaries
    src/research_analyzer.py  key points as checked JSON
    src/report_generator.py   final report
    utils/helpers.py        validation and safety
    tests/test_pipeline.py  offline tests

## Install and configure
1. `python -m venv .venv`, then activate (Windows: `.venv\Scripts\activate`; Linux/Mac: `source .venv/bin/activate`).
2. `pip install -r requirements.txt`
3. Copy `.env.example` to `.env` and add `TAVILY_API_KEY` (free key from tavily.com).
4. Install Ollama (ollama.com), then `ollama pull llama3.1:8b`. On a low-RAM PC use `llama3.2:3b` and set `OLLAMA_MODEL`.

Groq option: set `LLM_PROVIDER=groq` and `GROQ_API_KEY`. Groq retired its Llama 3.x models for free and developer accounts in August 2026, so the default Groq model is not Llama.

## Sidebar configuration
Run the app, then enter keys, choose the provider and pick a model in the sidebar.

Priority: sidebar value, then `.env`, then a warning. Sidebar keys are not written to disk. Restart the app after editing `.env`.

Security: masking only hides the text on screen. If you host the app for others, do not put your own keys in `.env`, because every visitor would use them.

## Troubleshooting
- Tavily key missing: check the file is named `.env` (not `.env.txt`) and sits beside `app.py`.
- Ollama unavailable: start Ollama and run `ollama list`.

## Run and test
    streamlit run app.py
    pytest -q

## Example workflow and output (illustrative format, not real results)
Topic "AI in Healthcare" → Search → Clean → Summarize → Analyze → Report

    ## 6. Research Findings
    - <finding taken from a source> [1]

## Limitations
Uses search snippets, not full pages. A citation shows which source was given for a claim; it does not prove the claim. Local models are slow on CPU. The injection filter is basic.

## Future enhancements
Full-page extraction, PDF export.

## Author
Muhammad Anees, AI & Data Science student and developer.
GitHub: https://github.com/aneessheikh1590-glitch
Email: aneessheikh1590@gmail.com
