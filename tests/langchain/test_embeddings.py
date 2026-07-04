from app.langchain.adapters.openai_embeddings import LangChainEmbeddings
from app.langchain.adapters.pdf_loader import LangChainLoader
from app.langchain.adapters.recursive_text_splitter import LangChainSplitter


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
