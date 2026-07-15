from abc import ABC, abstractmethod
from archive.v2_planner_and_execution.models.chunk_embedding import ChunkEmbedding
from archive.v2_planner_and_execution.models.chunk import Chunk


class BaseEmbedder(ABC):
        
    @abstractmethod
    def embed(self, chunk: list[Chunk]) -> list[ChunkEmbedding]:
        """
        Generate Embeddings for Chunk
        """
        pass