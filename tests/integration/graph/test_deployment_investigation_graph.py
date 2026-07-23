from uuid import uuid4

from app.graph.graph import RAGGraph
from app.infrastructure.adapters.openai_chat_model import LangChainOpenAIChatModel
from app.infrastructure.adapters.openai_embeddings import LangChainOpenAIEmbeddings
from app.infrastructure.adapters.qdrant_vectorstore import LangChainQdrantVectorStore
from app.application.rag.retriever import Retriever


def main():
    embeddings = LangChainOpenAIEmbeddings()

    vectorstore = LangChainQdrantVectorStore(
        embedding_model=embeddings,
    )

    retriever = Retriever(
        vector_store=vectorstore,
    )

    llm = LangChainOpenAIChatModel()

    graph = RAGGraph(llm, retriever)

    thread_id = str(uuid4())

    answer = graph.invoke(
        question="Why is nginx deployment failing?",
        thread_id=thread_id,
    )

    print(answer)


if __name__ == "__main__":
    main()