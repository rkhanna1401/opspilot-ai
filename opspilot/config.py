"""Settings, read from environment variables or `.env`."""

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    openai_api_key: SecretStr = SecretStr("")
    openai_base_url: str | None = None  # any OpenAI-compatible endpoint, including local models
    chat_model: str = "gpt-5.4-mini"
    embedding_model: str = "text-embedding-3-small"

    qdrant_url: str = "http://localhost:6333"
    runbook_collection: str = "runbooks"

    # The agent only ever sees this one namespace, in this one cluster.
    kube_context: str = "k3d-opspilot"
    kube_namespace: str = "opspilot-demo"
