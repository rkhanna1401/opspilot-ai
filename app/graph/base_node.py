from abc import ABC, abstractmethod


class BaseNode(ABC):

    def __call__(self, state):
        return self.run(state)

    @abstractmethod
    def run(self, state):
        ...