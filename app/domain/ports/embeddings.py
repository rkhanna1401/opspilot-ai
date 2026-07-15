from typing import Protocol


class BaseEmbeddings(Protocol):

    @property
    def provider(self):
        ...