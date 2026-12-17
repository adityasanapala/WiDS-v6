"""Settings. (Provided: you do not need to change this file.)

Values come from environment variables, or from a file called .env in the
project folder. Copy .env.example to .env to get started.
"""
import os
from dataclasses import dataclass

from dotenv import load_dotenv

# Every provider here accepts the same "OpenAI-style" requests, so one client
# library works with all of them. Only the address, key and model name change.
PROVIDERS = {
    "gemini": {
        "base_url": "https://generativelanguage.googleapis.com/v1beta/openai/",
        "key_name": "GEMINI_API_KEY",
        "model": "gemini-3.8-flash",
    },
    "groq": {
        "base_url": "https://api.groq.com/openai/v1",
        "key_name": "GROQ_API_KEY",
        "model": "openai/gpt-oss-120b",
    },
    "ollama": {
        "base_url": "http://localhost:11434/v1",
        "key_name": None,  # runs on your own computer, so no key
        "model": "qwen3.5",
    },
    "openai": {
        "base_url": "https://api.openai.com/v1",
        "key_name": "OPENAI_API_KEY",
        "model": None,  # set AURORA_MODEL yourself
    },
}


@dataclass
class Settings:
    provider: str
    base_url: str
    api_key: str
    model: str


def load_settings() -> Settings:
    load_dotenv()
    provider = os.getenv("AURORA_PROVIDER", "gemini").strip().lower()
    if provider not in PROVIDERS:
        raise RuntimeError(
            f"AURORA_PROVIDER is '{provider}'. Choose one of: {', '.join(PROVIDERS)}."
        )
    info = PROVIDERS[provider]

    api_key = "not-needed"
    if info["key_name"]:
        api_key = os.getenv(info["key_name"], "").strip()
        if not api_key:
            raise RuntimeError(
                f"{info['key_name']} is missing. Add it to your .env file (see docs/setup.md)."
            )

    model = os.getenv("AURORA_MODEL", "").strip() or info["model"]
    if not model:
        raise RuntimeError("Set AURORA_MODEL in your .env file for this provider.")
    base_url = os.getenv("AURORA_BASE_URL", "").strip() or info["base_url"]
    return Settings(provider, base_url, api_key, model)
