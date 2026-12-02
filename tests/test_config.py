import pytest

from accounting_agent.config import get_openrouter_api_key


def test_get_openrouter_api_key_returns_environment_value(monkeypatch):
    monkeypatch.setenv("OPENROUTER_API_KEY", "test-key")

    assert get_openrouter_api_key() == "test-key"


def test_get_openrouter_api_key_requires_configuration(monkeypatch):
    monkeypatch.setenv("OPENROUTER_API_KEY", "")

    with pytest.raises(RuntimeError, match="OPENROUTER_API_KEY is missing"):
        get_openrouter_api_key()
