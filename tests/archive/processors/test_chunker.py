from app.ingestion.processors.chunker import TextChunker
from app.models.document import Document

doc = Document(
    content="ABCDEFGHIJKLMNOPQRSTUVWXYZ" * 10,
    source="sample.txt",
)

chunker = TextChunker(
    chunk_size=20,
    overlap=5,
)

chunks = chunker.split(doc)

for chunk in chunks:
    print("=" * 50)
    print(chunk.id)
    print(chunk.content)