from dataclasses import dataclass

from app.models.chunk import Chunk


@dataclass
class ChunkEmbedding:
    """
    Represents an embedding generated for a chunk.
    """

    chunk: Chunk
    vector: list[float]
    model: str
    dimensions: int