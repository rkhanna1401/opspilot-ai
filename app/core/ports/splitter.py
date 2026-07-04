from typing import Protocol

from langchain_core.documents import Document


class BaseSplitter(Protocol):

    def split(
        self,
        documents: list[Document],
    ) -> list[Document]:
        ...