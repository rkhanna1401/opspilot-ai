from abc import ABC, abstractmethod
from app.graph.rag_state import RAGState

class BaseNode(ABC):

    @abstractmethod
    def __call__(self, state: RAGState) -> RAGState:
        pass