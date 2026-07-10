from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """
    Central application configuration.

    Responsibility:
        Load configuration from environment variables.

    Why?
        No other class should directly access os.getenv().
    """

    OPENAI_API_KEY: str = ""

    KUBECONFIG: str = ""

    KUBERNETES_NAMESPACE: str = "default"

    GITHUB_TOKEN: str = ""

    GITHUB_REPOSITORY: str = ""

    EMBEDDING_MODEL: str = "text-embedding-3-small"

    CHAT_MODEL: str = "gpt-5.4-mini"

    QDRANT_HOST: str = "localhost"

    QDRANT_PORT: int = 6333

    COLLECTION_NAME: str = "opspilot"

    class Config:
        env_file = ".env"


settings = Settings()