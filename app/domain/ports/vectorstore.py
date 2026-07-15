from typing import Protocol

from langchain_core.documents import Document


class BaseVectorStore(Protocol):

    def add_documents(
        self,
        documents: list[Document],
    ):
        ...

    def as_retriever(self):
        ...