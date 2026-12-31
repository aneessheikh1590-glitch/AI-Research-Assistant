"""Central configuration: .env defaults, sidebar overrides and validation."""
import os
import requests
from dotenv import load_dotenv

load_dotenv()

PROVIDERS = ["ollama", "groq"]
GROQ_MODELS = ["openai/gpt-oss-120b", "openai/gpt-oss-20b"]
OLLAMA_DEFAULT = "llama3.1:8b"

def _count(value: str) -> int:
    """Invalid values fall back to 8; Tavily allows at most 20."""
    try:
        return min(max(int(value), 1), 20)
    except ValueError:
        return 8

def _env(name: str, default: str = "") -> str:
    """A blank line in .env counts as not set."""
    return os.getenv(name, "").strip() or default

def get_settings(**overrides: str) -> dict:
    """Non-empty overrides (sidebar) win; otherwise the .env value is used."""
    provider = _env("LLM_PROVIDER", "ollama").lower()
    settings = {
        "tavily_key": _env("TAVILY_API_KEY"),
        "provider": provider if provider in PROVIDERS else "ollama",
        "ollama_model": _env("OLLAMA_MODEL", OLLAMA_DEFAULT),
        "ollama_url": _env("OLLAMA_BASE_URL", "http://localhost:11434"),
        "groq_key": _env("GROQ_API_KEY"),
        "groq_model": _env("GROQ_MODEL", GROQ_MODELS[0]),
        "max_results": _count(_env("MAX_RESULTS", "8")),
    }
    settings.update({k: v.strip() for k, v in overrides.items() if v and v.strip()})
    return settings

def ollama_models(url: str) -> list[str] | None:
    """Installed model names, or None if Ollama cannot be reached."""
    try:
        r = requests.get(f"{url.rstrip('/')}/api/tags", timeout=2)
        r.raise_for_status()
        return [m["name"] for m in r.json()["models"]]
    except (requests.RequestException, ValueError, KeyError, TypeError):
        return None

def config_problems(cfg: dict, installed: list[str] | None = None) -> list[str]:
    """Messages for everything that would stop a research run."""
    problems = []
    if not cfg["tavily_key"]:
        problems.append("Configure your Tavily API key in the sidebar or .env file to start web research.")
    if cfg["provider"] == "groq":
        if not cfg["groq_key"]:
            problems.append("Groq is selected, but its API key is not configured. "
                            "Add your key in the sidebar or .env file.")
    elif installed is None:
        problems.append("Cannot connect to Ollama. Make sure the Ollama service is running "
                        "and the selected model is available.")
    else:
        model = cfg["ollama_model"]
        if (model if ":" in model else f"{model}:latest") not in installed:
            problems.append(f"Ollama model '{model}' is not installed. Run: ollama pull {model}")
    return problems
