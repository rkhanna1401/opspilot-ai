from abc import ABC, abstractmethod

from app.models.chunk_embedding import ChunkEmbedding
from app.models.chunk import Chunk


class BaseVectorStore(ABC):

    @abstractmethod
    def upsert(
        self,
        embeddings: list[ChunkEmbedding]
    ) -> None:
        """
        Store embeddings.
        """
        pass

    @abstractmethod
    def search(
        self,
        query_embedding: list[float],
        limit: int = 5,
    ) -> list[Chunk]:
        """
        Return the most similar chunks.
        """
        pass