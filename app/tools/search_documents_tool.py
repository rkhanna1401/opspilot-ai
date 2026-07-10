from app.core.ports.base_tool import BaseTool
from app.models.tool_result import ToolResult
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

    def execute(self, action: str, input: dict) -> ToolResult:

        if action != "search_documents":
            raise ValueError(f"Unsupported action: {action}")

        question = input["query"]

        docs = self.retriever.retrieve(question)

        context = "\n\n".join(
            doc.page_content
            for doc in docs
        )

        return ToolResult(
            tool=self.name,
            context=context,
        )
    

    