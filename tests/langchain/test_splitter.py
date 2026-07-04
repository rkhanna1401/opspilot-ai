from app.langchain.adapters.pdf_loader import LangChainLoader
from app.langchain.adapters.recursive_text_splitter import LangChainSplitter

documents = LangChainLoader.load_pdf(
    "samples/pdf/kubernetes_runbook.pdf"
)

splitter = LangChainSplitter(
    chunk_size=500,
    chunk_overlap=100,
)

chunks = splitter.split(documents)

print(f"Original pages : {len(documents)}")
print(f"Chunks         : {len(chunks)}")

print()

print(chunks[0].page_content)

print()

print(chunks[0].metadata)