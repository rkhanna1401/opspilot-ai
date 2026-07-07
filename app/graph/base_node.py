from abc import ABC, abstractmethod
from app.graph.state import RAGState

class BaseNode(ABC):

    @abstractmethod
    def __call__(self, state: RAGState) -> RAGState:
        pass