from langchain_qdrant import QdrantVectorStore
from qdrant_client import QdrantClient
from app.domain.ports.vectorstore import BaseVectorStore
from langchain_core.documents import Document
from app.domain.ports.embeddings import BaseEmbeddings
from app.core.config.settings import settings

# Adapter around LangChain's Qdrant implementation.
# Calls
# similarity_search()
class LangChainQdrantVectorStore(BaseVectorStore):

    def __init__(
        self,
        embedding_model: BaseEmbeddings,
    ):

        self.client = QdrantClient(
            host=settings.QDRANT_HOST,
            port=settings.QDRANT_PORT,
        )

        self.vectorstore = QdrantVectorStore(
        client=self.client,
        collection_name=settings.COLLECTION_NAME,
        embedding=embedding_model.provider,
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