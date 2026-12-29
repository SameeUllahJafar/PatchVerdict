"""Settings read from environment variables or a local .env file."""

from pathlib import Path

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Runtime settings. Every environment variable starts with ``BUGFINDER_``."""

    model_config = SettingsConfigDict(env_prefix="BUGFINDER_", env_file=".env", extra="ignore")

    llm_provider: str = ""
    llm_model: str = ""
    llm_api_key: SecretStr = SecretStr("")
    data_dir: Path = Path("data")
    max_tool_calls: int = Field(default=10, ge=1)
