from pathlib import Path

from app.application.ingestion.base import BaseLoader
from archive.v2_planner_and_execution.models.document import Document

class MarkdownLoader(BaseLoader):

    def load(self, file_path) -> list[Document]:
        with open(file_path,encoding="utf-8") as file:
            content = file.read()
        
        return [
            Document(
                content=content,
                source=file_path,
                metadata={
                    "document_type":"markdown",
                    "file_name": Path(file_path).name,
                    "extension": Path(file_path).suffix, 
                }
            )
        ]

