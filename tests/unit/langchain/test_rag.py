from app.langchain.adapters.openai_chat_model import LangChainChatModel
from app.langchain.adapters.openai_embeddings import LangChainOpenAIEmbeddings
from app.langchain.adapters.qdrant_vectorstore import LangChainQdrantVectorStore
from archive.v1_rag_graph_sdk.rag.rag_chain import RAGChain
from app.application.rag.retriever import Retriever

embedder = LangChainOpenAIEmbeddings()

store = LangChainQdrantVectorStore(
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