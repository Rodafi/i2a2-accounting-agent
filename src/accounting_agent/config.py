"""Application configuration loaded from the environment."""

import os
from pathlib import Path

from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parents[2]


def get_openrouter_api_key() -> str:
    """Return the OpenRouter API key or explain how to configure it."""
    load_dotenv(PROJECT_ROOT / ".env")
    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        raise RuntimeError(
            "OPENROUTER_API_KEY is missing. Copy .env.example to .env "
            "and add your OpenRouter key."
        )
    return api_key
