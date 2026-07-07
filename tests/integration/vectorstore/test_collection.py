from app.vectorstore.qdrant_vector_store import (
    QdrantVectorStore,
)

store = QdrantVectorStore()

store.create_collection()