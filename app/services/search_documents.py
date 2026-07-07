from app.core.ports.tool import BaseTool
from app.rag.rag_chain import RAGChain

class SearchDocumentsTool(BaseTool):

    def __init__(self, rag_chain: RAGChain):
        self.rag_chain = rag_chain

    def execute(self, question: str):
        return self.rag_chain.invoke(question)