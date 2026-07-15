from pathlib import Path

from app.application.ingestion.base import BaseLoader
from archive.v2_planner_and_execution.models.document import Document


class PdfLoader(BaseLoader):

    def load(self, file_path: str) -> list[Document]:

        raise NotImplementedError(
            "PDF support yet to be implemented"
        )