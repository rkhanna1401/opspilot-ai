from dataclasses import dataclass


@dataclass
class OpenAIConfig:
    """
    Configuration required by OpenAI services.
    """

    api_key: str