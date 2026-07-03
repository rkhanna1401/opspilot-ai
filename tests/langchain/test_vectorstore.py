from app.langchain.adapters.embeddings import LangChainEmbeddings
from app.langchain.adapters.loaders import LangChainLoader
from app.langchain.adapters.splitter import LangChainSplitter
from app.langchain.adapters.vectorstore import LangChainVectorStore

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