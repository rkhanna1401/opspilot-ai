from pathlib import Path

from app.ingestion.base import BaseLoader
from app.models.document import Document


class PdfLoader(BaseLoader):

    def load(self, file_path: str) -> list[Document]:

        raise NotImplementedError(
            "PDF support yet to be implemented"
        )