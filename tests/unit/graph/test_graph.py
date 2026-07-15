from app.graph.graph import RAGGraph
from app.langchain.adapters.openai_chat_model import LangChainOpenAIChatModel
from app.application.rag.retriever import Retriever
from app.langchain.adapters.qdrant_vectorstore import LangChainQdrantVectorStore
from app.langchain.adapters.openai_embeddings import LangChainOpenAIEmbeddings

embedding = LangChainOpenAIEmbeddings()
llm = LangChainOpenAIChatModel()

vectorstore = LangChainQdrantVectorStore(embedding)
retriever = Retriever(vectorstore)

graph = RAGGraph(llm, retriever)

print("----- Greeting -----")
print(graph.invoke("Hi"))

print("\n----- Search Document Tool -----")
response = graph.invoke("What is OOMKilled?")

print(response)


print("\n----- Logs Tool -----")
response = graph.invoke("Show me pod logs")

print(response)
