from pathlib import Path

from app.ingestion.base import BaseLoader
from app.ingestion.loaders.json_loader import JsonLoader
from app.ingestion.loaders.log_loader import LogLoader
from app.ingestion.loaders.markdown_loader import MarkdownLoader
from app.ingestion.loaders.pdf_loader import PdfLoader
from app.ingestion.loaders.yaml_loader import YamlLoader


class LoaderManager:

    def __init__(self):
        self._loaders = {
            ".pdf": PdfLoader,
            ".log": LogLoader,
            ".yaml": YamlLoader,
            ".yml": YamlLoader,
            ".json": JsonLoader,
            ".md": MarkdownLoader,
        }


    def get_loader(self, file_path: str) -> BaseLoader:

        extension = Path(file_path).suffix.lower()

        loader = self._loaders.get(extension)

        if loader is None:
            raise ValueError(
                f"Unsupported file type: {extension}"
            )

        return loader()