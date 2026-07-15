from archive.v2_planner_and_execution.models.chunk import Chunk
from archive.v2_planner_and_execution.models.document import Document


class TextChunker:

    def __init__(
        self,
        chunk_size: int = 1000,
        overlap: int = 200,
    ):

        if overlap >= chunk_size:
            raise ValueError(
                "Overlap must be smaller than chunk size."
            )

        self.chunk_size = chunk_size
        self.overlap = overlap

    def split(
        self,
        document: Document,
    ) -> list[Chunk]:

        chunks = []
        text = document.content
        start = 0
        chunk_number = 1

        while start < len(text):
            end = start + self.chunk_size
            chunk_text = text[start:end]
            chunks.append(
                Chunk(
                    id=f"{document.source}_{chunk_number}",
                    content=chunk_text,
                    source=document.source,
                    metadata=document.metadata.copy(),
                )
            )

            start += (
                self.chunk_size
                - self.overlap
            )

            chunk_number += 1

        return chunks