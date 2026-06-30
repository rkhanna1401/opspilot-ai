from abc import ABC, abstractmethod
from app.models.chunk_embedding import ChunkEmbedding
from app.models.chunk import Chunk


class BaseEmbedder(ABC):
        
    @abstractmethod
    def embed(self, chunk: list[Chunk]) -> list[ChunkEmbedding]:
        """
        Generate Embeddings for Chunk
        """
        pass