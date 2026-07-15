from langchain_core.documents import Document
from app.domain.ports.base_retriever import BaseRetriever

# High-level retrieval service.

# Calls Vector Store.
class Retriever(BaseRetriever):

    def __init__(self, vector_store):

        self.retriever = vector_store.as_retriever()

    def retrieve(
        self,
        query: str,
    ) -> list[Document]:

        return self.retriever.invoke(query)