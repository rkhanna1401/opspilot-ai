from dataclasses import dataclass


@dataclass
class GitHubConfig:
    """
    Configuration required by GitHub tools.
    """

    token: str

    repository: str