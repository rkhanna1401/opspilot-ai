from typing import Protocol


class BaseChatModel(Protocol):

    @property
    def provider(self):
        ...

    def invoke(
        self,
        prompt,
    ) -> str:
        ...