from app.core.base_embedder import BaseEmbedder
from app.core.config import MODEL
from app.core.openai_client import client
from app.models.chunk import Chunk
from app.models.chunk_embedding import ChunkEmbedding


class OpenAIEmbedder(BaseEmbedder):

    def embed(
        self,
        chunks: list[Chunk]
    ) -> list[ChunkEmbedding]:

        texts = [chunk.content for chunk in chunks]

        response = client.embeddings.create(
            model=MODEL,
            input=texts
        )

        embeddings = []

        for chunk, embedding in zip(chunks, response.data):

            embeddings.append(
                ChunkEmbedding(
                    chunk=chunk,
                    vector=embedding.embedding,
                    model=MODEL,
                    dimensions=len(embedding.embedding),
                )
            )

        return embeddings