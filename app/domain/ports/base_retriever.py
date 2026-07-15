from typing import Protocol

from langchain_core.documents import Document


class BaseRetriever(Protocol):

    def retrieve(
        self,
        query: str,
    ) -> list[Document]:
        ...