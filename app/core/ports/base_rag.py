from abc import ABC, abstractmethod
from typing import Any


class BaseRAG(ABC):

    @abstractmethod
    def invoke(self, question: str) -> Any:
        """Run a RAG query."""
        pass