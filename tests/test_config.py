import json
from pathlib import Path

import pytest
import requests
from streamlit.testing.v1 import AppTest

from config.settings import config_problems, get_settings
from src import pipeline, summarizer

APP = str(Path(__file__).parents[1] / "app.py")


@pytest.fixture(autouse=True)
def env(monkeypatch):
    for name in ("LLM_PROVIDER", "OLLAMA_MODEL", "GROQ_MODEL", "OLLAMA_BASE_URL"):
        monkeypatch.setenv(name, "")
    monkeypatch.setenv("TAVILY_API_KEY", "env-tavily")
    monkeypatch.setenv("GROQ_API_KEY", "env-groq")


@pytest.mark.parametrize("field, fallback", [("tavily_key", "env-tavily"), ("groq_key", "env-groq")])
def test_key_priority(field, fallback):
    assert get_settings(**{field: "typed"})[field] == "typed"
    assert get_settings(**{field: "  "})[field] == fallback


def test_provider_requirements(monkeypatch):
    monkeypatch.setenv("GROQ_API_KEY", "")
    assert config_problems(get_settings(), ["llama3.1:8b"]) == []
    assert "Groq" in config_problems(get_settings(provider="groq"))[0]
    assert "Ollama" in config_problems(get_settings(), None)[0]


@pytest.mark.parametrize("provider, attr", [("ollama", "model"), ("groq", "model_name")])
def test_selected_model_reaches_client(monkeypatch, provider, attr):
    from langchain_groq import ChatGroq
    from langchain_ollama import ChatOllama
    cls, used = {"ollama": ChatOllama, "groq": ChatGroq}[provider], []
    def fake_invoke(self, *a, **k):
        used.append(getattr(self, attr))
        return type("Reply", (), {"content": "ok"})()
    monkeypatch.setattr(cls, "invoke", fake_invoke)
    cfg = get_settings(provider=provider, **{f"{provider}_model": "my-model"})
    summarizer.get_llm(cfg)("hi")
    assert used == ["my-model"]


def test_missing_tavily_key(monkeypatch):
    monkeypatch.setenv("TAVILY_API_KEY", "")
    with pytest.raises(pipeline.ResearchError, match="TAVILY_API_KEY"):
        pipeline.run("AI in health", get_settings(), llm=lambda *a, **k: "")


def test_ui_masks_keys_and_never_logs_them(monkeypatch, caplog):
    def offline(*a, **k):
        raise requests.ConnectionError("secret-123")
    monkeypatch.setattr(requests, "get", offline)
    monkeypatch.setattr(requests, "post", offline)
    monkeypatch.setenv("LLM_PROVIDER", "groq")
    app = AppTest.from_file(APP, default_timeout=30).run()
    keys = app.sidebar.text_input
    assert [k.proto.type for k in keys[:2]] == [1, 1]  # 1 = password
    keys[0].input("secret-123")
    app.main.text_input[0].input("AI in health")
    app.button[0].click().run()
    assert "search service" in app.error[0].value and not app.exception
    assert "secret-123" not in caplog.text + json.dumps([e.value for e in app.error])
    app.sidebar.selectbox[0].select("ollama").run()
    assert app.button[0].disabled and "Ollama" in app.warning[0].value
