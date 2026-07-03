from app.rag.chat_model import LangChainChatModel
from app.langchain.adapters.embeddings import LangChainEmbeddings
from app.langchain.adapters.vectorstore import LangChainVectorStore
from app.rag.rag_chain import RAGChain
from app.rag.retriever import Retriever

embedder = LangChainEmbeddings()

store = LangChainVectorStore(
    embedder.provider
)

retriever = Retriever(store)

llm = LangChainChatModel()

rag = RAGChain(
    retriever,
    llm,
)

response = rag.invoke(
    "Why was the pod OOMKilled?"
)

print(response.content)