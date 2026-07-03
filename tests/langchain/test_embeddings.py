from app.langchain.adapters.embeddings import LangChainEmbeddings
from app.langchain.adapters.loaders import LangChainLoader
from app.langchain.adapters.splitter import LangChainSplitter


documents = LangChainLoader.load_pdf(
    "samples/pdf/kubernetes_runbook.pdf"
)

chunks = LangChainSplitter().split(documents)

embeddings = LangChainEmbeddings()

vectors = embeddings.embed_documents(chunks)

print()
print(len(vectors))
print(len(vectors[0]))
print("Query Output:")
query = embeddings.embed_query(
    "Why was the pod OOMKilled?"
)

print(len(query))
