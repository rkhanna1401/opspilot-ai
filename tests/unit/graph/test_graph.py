from app.graph.graph import RAGGraph
from app.langchain.adapters.openai_chat_model import LangChainOpenAIChatModel
from app.rag.retriever import Retriever
from app.langchain.adapters.qdrant_vectorstore import LangChainQdrantVectorStore
from app.langchain.adapters.openai_embeddings import LangChainOpenAIEmbeddings

embedding = LangChainOpenAIEmbeddings()
llm = LangChainOpenAIChatModel()

vectorstore = LangChainQdrantVectorStore(embedding)
retriever = Retriever(vectorstore)

graph = RAGGraph(llm, retriever)

print("----- Greeting -----")
print(graph.invoke("Hi"))

print("\n----- RAG -----")
response = graph.invoke("What is OOMKilled?")

print(response.content)

print("\n----- Metadata -----")
print(response.response_metadata)