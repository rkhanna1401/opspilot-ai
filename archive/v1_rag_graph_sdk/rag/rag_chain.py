from app.application.rag.prompt import RAG_PROMPT
from app.domain.ports.base_chat_model import BaseChatModel
from app.domain.ports.base_retriever import BaseRetriever
from app.domain.ports.base_rag import BaseRAG

class RAGChain(BaseRAG):

    def __init__(
        self,
        retriever: BaseRetriever,
        llm: BaseChatModel,
    ):

        self.retriever = retriever
        self.llm = llm
    
    def invoke(self, question: str) -> str:
        documents = self.retriever.retrieve(question)

        context = "\n\n".join(document.page_content for document in documents)

        prompt = RAG_PROMPT.invoke({
            "context":context,
            "question":question

        })
        return self.llm.invoke(prompt)