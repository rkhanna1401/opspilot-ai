from langchain_qdrant import QdrantVectorStore
from qdrant_client import QdrantClient
from app.core.ports.vectorstore import BaseVectorStore
from langchain_core.documents import Document
from langchain_core.embeddings import Embeddings

from app.core.config import (
    COLLECTION_NAME,
    QDRANT_HOST,
    QDRANT_PORT,
)


class LangChainQdrantVectorStore(BaseVectorStore):

    def __init__(
        self,
        embedding_model: Embeddings,
    ):

        self.client = QdrantClient(
            host=QDRANT_HOST,
            port=QDRANT_PORT,
        )

        self.vectorstore = QdrantVectorStore(
            client=self.client,
            collection_name=COLLECTION_NAME,
            embedding=embedding_model,
        )

    def add_documents(
        self,
        documents: list[Document],
    ):

        self.vectorstore.add_documents(
            documents
        )

    def as_retriever(self):

        return self.vectorstore.as_retriever()