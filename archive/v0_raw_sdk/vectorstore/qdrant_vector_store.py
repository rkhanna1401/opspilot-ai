from qdrant_client.models import Distance, VectorParams

from app.core.config import (
    COLLECTION_NAME,
)
from app.vectorstore.qdrant_client import client


class QdrantVectorStore:

    def create_collection(self):

        collections = client.get_collections()

        names = [
            c.name
            for c in collections.collections
        ]

        if COLLECTION_NAME in names:
            print("Collection already exists.")
            return

        client.create_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=VectorParams(
                size=1536,
                distance=Distance.COSINE,
            ),
        )

        print("Collection created.")