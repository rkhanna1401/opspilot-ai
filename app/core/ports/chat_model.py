from typing import Protocol

from langchain_core.messages import BaseMessage


class BaseChatModel(Protocol):

    @property
    def provider(self):
        ...

    def invoke(
        self,
        prompt,
    ) -> BaseMessage:
        ...