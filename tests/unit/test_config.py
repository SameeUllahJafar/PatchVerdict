import os
from pathlib import Path

import pytest

from bugfinder.config import Settings


@pytest.fixture(autouse=True)
def clean_env(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Keep the developer's .env file and variables out of these tests."""
    monkeypatch.chdir(tmp_path)
    for name in list(os.environ):
        if name.startswith("BUGFINDER_"):
            monkeypatch.delenv(name)


def test_defaults() -> None:
    settings = Settings()

    assert settings.data_dir == Path("data")
    assert settings.max_tool_calls == 10


def test_reads_environment_and_hides_the_key(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("BUGFINDER_LLM_API_KEY", "not-a-real-key")

    settings = Settings()

    assert settings.llm_api_key.get_secret_value() == "not-a-real-key"
    assert "not-a-real-key" not in repr(settings)
