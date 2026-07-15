from abc import ABC, abstractmethod
from archive.v2_planner_and_execution.models.document import Document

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