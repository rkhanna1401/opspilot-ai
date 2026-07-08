from app.core.ports.base_tool import BaseTool
from archive.v1_rag_graph_sdk.rag.rag_chain import RAGChain
from app.core.ports.base_retriever import BaseRetriever

# Responsible ONLY for retrieving knowledge.

# It does not call OpenAI.

# It only returns context.
class SearchDocumentsTool(BaseTool):

    @property
    def name(self):
        return "search_documents"

    def __init__(self, retriever: BaseRetriever):
        self.retriever = retriever

    def execute(self, question: str):

        docs = self.retriever.retrieve(question)

        return "\n\n".join(
            doc.page_content
            for doc in docs
        )