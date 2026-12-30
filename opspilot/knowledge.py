"""The RAG half: runbooks are split by heading, embedded and stored in Qdrant.

Load them (safe to repeat, it replaces the collection):  uv run python -m opspilot.knowledge
"""

from pathlib import Path

from langchain_core.documents import Document
from langchain_core.embeddings import Embeddings
from langchain_openai import OpenAIEmbeddings
from langchain_qdrant import QdrantVectorStore
from langchain_text_splitters import MarkdownHeaderTextSplitter

from opspilot.config import Settings

RUNBOOKS = Path(__file__).parent.parent / "runbooks"


def load_chunks(folder: Path = RUNBOOKS) -> list[Document]:
    """One chunk per section, with its title kept in the text so that it is embedded too."""
    splitter = MarkdownHeaderTextSplitter([("#", "title"), ("##", "section")], strip_headers=True)
    chunks = []
    for path in sorted(folder.glob("*.md")):
        for part in splitter.split_text(path.read_text(encoding="utf-8")):
            heading = " - ".join(part.metadata.values())
            chunks.append(Document(f"{heading}\n{part.page_content}", metadata={"source": path.name}))
    return chunks


def build_index(chunks: list[Document], embeddings: Embeddings, **qdrant) -> QdrantVectorStore:
    return QdrantVectorStore.from_documents(chunks, embeddings, force_recreate=True, **qdrant)


def openai_embeddings(settings: Settings) -> OpenAIEmbeddings:
    return OpenAIEmbeddings(
        model=settings.embedding_model, api_key=settings.openai_api_key, base_url=settings.openai_base_url
    )


def open_index(settings: Settings) -> QdrantVectorStore:
    return QdrantVectorStore.from_existing_collection(
        settings.runbook_collection, openai_embeddings(settings), url=settings.qdrant_url
    )


def main() -> None:
    settings = Settings()
    chunks = load_chunks()
    build_index(
        chunks,
        openai_embeddings(settings),
        url=settings.qdrant_url,
        collection_name=settings.runbook_collection,
    )
    print(f"Loaded {len(chunks)} sections from {RUNBOOKS.name}/ into '{settings.runbook_collection}'.")


if __name__ == "__main__":
    main()
