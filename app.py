import logging

import streamlit as st

from config.settings import GROQ_MODELS, PROVIDERS, config_problems, get_settings, ollama_models
from src.pipeline import run
from utils.helpers import ResearchError, escape_dollars

CUSTOM = "Custom model"
log = logging.getLogger("research_assistant")


def sidebar() -> tuple[dict, list[str]]:
    """Draw the sidebar and return (effective settings, blocking problems)."""
    env = get_settings()
    with st.sidebar:
        st.header("AI Research Assistant")
        st.caption("Web research with cited sources.")
        st.subheader("API keys")
        tavily = st.text_input("Tavily API key", type="password", placeholder="Empty = use .env")
        groq = st.text_input("Groq API key", type="password", placeholder="Empty = use .env")
        st.subheader("Model")
        provider = st.selectbox("LLM Provider", PROVIDERS, index=PROVIDERS.index(env["provider"]))
        installed = ollama_models(env["ollama_url"]) if provider == "ollama" else None
        key = f"{provider}_model"
        known = installed or [] if provider == "ollama" else GROQ_MODELS
        options = list(dict.fromkeys([env[key], *known])) + [CUSTOM]
        model = st.selectbox("Model name", options, key=key)
        if model == CUSTOM:
            model = st.text_input("Custom model name", key=f"{provider}_custom").strip() or env[key]
        cfg = get_settings(tavily_key=tavily, groq_key=groq, provider=provider, **{key: model})

        st.subheader("Status")
        st.write(f"Provider: {provider}")
        st.write("Tavily: " + ("key configured" if cfg["tavily_key"] else "key missing"))
        if provider == "groq":
            st.write("Groq: " + ("key configured" if cfg["groq_key"] else "key missing"))
            st.write("Ollama: not checked")
        else:
            st.write("Groq: not required")
            st.write("Ollama: " + ("connected" if installed is not None else "unavailable"))
        with st.expander("How to configure"):
            st.markdown("Get keys at tavily.com and console.groq.com. Type them above or put them "
                        "in `.env`. For Ollama, start it and pull a model: `ollama pull llama3.1:8b`.")
    return cfg, config_problems(cfg, installed)


def cited(items: list[dict], urls: dict) -> None:
    if not items:
        st.caption("None identified in the collected sources.")
    for x in items:
        links = " ".join(f"[[{i}]](<{urls[i]}>)" for i in x["sources"])
        st.markdown(escape_dollars(f"- {x['text']} {links}"))


def show(result: dict) -> None:
    analysis, sources = result["analysis"], result["sources"]
    urls = {s["id"]: s["url"] for s in sources}
    a, b, c = st.columns(3)
    a.metric("Sources", len(sources))
    b.metric("Findings", len(analysis["findings"]))
    c.metric("Key points", len(analysis["facts"]))
    tabs = st.tabs(["Summary", "Findings", "Key points", "Analysis", "Conclusion", "Sources", "Full report"])
    with tabs[0]:
        st.subheader("Executive summary")
        st.markdown(escape_dollars(result["summary"]))
    with tabs[1]:
        st.subheader("Important findings")
        cited(analysis["findings"], urls)
    with tabs[2]:
        st.subheader("Key points")
        cited(analysis["facts"], urls)
        for concept in analysis["concepts"]:
            st.markdown(escape_dollars(f"- {concept}"))
    with tabs[3]:
        for name in ("observations", "trends", "similarities", "differences", "contradictions"):
            with st.expander(name.title()):
                cited(analysis[name], urls)
        with st.expander("AI interpretation (not a source fact)"):
            for line in analysis["interpretations"]:
                st.markdown(escape_dollars(f"- {line}"))
    with tabs[4]:
        st.markdown(escape_dollars(analysis["conclusion"]))
    with tabs[5]:
        for s in sources:
            with st.container(border=True):
                st.markdown(escape_dollars(f"**{s['id']}. {s['title']}**"))
                st.caption(s["domain"])
                st.markdown(escape_dollars(s["summary"]))
                st.markdown(f"<{s['url']}>")
    with tabs[6]:
        st.download_button("Download report", result["report"], "research_report.md")
        st.markdown(escape_dollars(result["report"]))


def main() -> None:
    st.set_page_config(page_title="AI Research Assistant", layout="wide")
    cfg, problems = sidebar()
    st.title("AI Research Assistant")
    st.write("Enter a topic to get a structured research report with source links.")
    topic = st.text_input("Research topic", placeholder="Artificial Intelligence in Healthcare")
    for problem in problems:
        st.warning(problem)
    if st.button("Research", type="primary", disabled=bool(problems)):
        st.session_state.pop("result", None)
        try:
            with st.status("Researching", expanded=True) as status:
                st.session_state.result = run(topic, cfg, progress=st.write)
                status.update(label="Research complete", state="complete", expanded=False)
        except ResearchError as e:
            st.error(str(e))
        except Exception as e:  # log the type only: messages could contain secrets
            log.error("Research failed: %s", type(e).__name__)
            st.error(f"Unexpected error ({type(e).__name__}). Please try again.")
    if result := st.session_state.get("result"):
        show(result)


main()
