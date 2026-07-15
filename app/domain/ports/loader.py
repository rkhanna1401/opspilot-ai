from typing import Protocol

from langchain_core.documents import Document


class BaseLoader(Protocol):

    def load(
        self,
        path: str,
    ) -> list[Document]:
        ...