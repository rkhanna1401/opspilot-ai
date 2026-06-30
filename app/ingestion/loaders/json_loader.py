from pathlib import Path

from app.ingestion.base import BaseLoader
from app.models.document import Document

class JsonLoader(BaseLoader):

    def load(self, file_path) -> list[Document]:
        with open(file_path,encoding="utf-8") as file:
            content = file.read()
        
        return [
            Document(
                content=content,
                source=file_path,
                metadata={
                    "document_type":"json",
                    "file_name": Path(file_path).name,
                    "extension": Path(file_path).suffix, 
                }
            )
        ]

