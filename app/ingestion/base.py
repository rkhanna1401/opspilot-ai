from abc import ABC, abstractmethod
from app.models.document import Document

class BaseLoader(ABC):
    """
    Base Class for all document loader
    """

    @abstractmethod
    def load(self,file_path: str) -> list[Document]:
        """
        Read a file and return one or more Document objects.
        """
        pass