from app.langchain.adapters.openai_embeddings import LangChainEmbeddings
from app.langchain.adapters.pdf_loader import LangChainLoader
from app.langchain.adapters.recursive_text_splitter import LangChainSplitter
from app.langchain.adapters.qdrant_vectorstore import LangChainVectorStore

documents = LangChainLoader.load_pdf(
    "samples/pdf/kubernetes_runbook.pdf"
)

chunks = LangChainSplitter().split(documents)

embedder = LangChainEmbeddings()

store = LangChainVectorStore(
    embedder.provider
)

store.add_documents(
    chunks
)

print("Documents added successfully.")