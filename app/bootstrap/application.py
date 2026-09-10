from app.application.rag.retriever import Retriever
from app.graph.graph import RAGGraph
from app.infrastructure.adapters.openai_chat_model import (
    LangChainOpenAIChatModel,
)
from app.infrastructure.adapters.openai_embeddings import (
    LangChainOpenAIEmbeddings,
)
from app.infrastructure.adapters.qdrant_vectorstore import (
    LangChainQdrantVectorStore,
)


def build_graph() -> RAGGraph:
    """
    Creates the complete OpsPilot graph with all dependencies.
    This is the application's composition root.
    """

    embeddings = LangChainOpenAIEmbeddings()

    vector_store = LangChainQdrantVectorStore(
        embedding_model=embeddings,
    )

    retriever = Retriever(
        vector_store=vector_store,
    )

    llm = LangChainOpenAIChatModel()

    return RAGGraph(
        llm=llm,
        retriever=retriever,
    )