from dataclasses import asdict
from multiprocessing import context
from typing import cast

from app.domain.models.tool_result import ToolResult
from app.domain.ports.base_tool import BaseTool
from app.domain.ports.base_retriever import BaseRetriever
from app.domain.requests.tool_request import ToolRequest

# Responsible ONLY for retrieving knowledge.

# It does not call OpenAI.

# It only returns context.
class SearchDocumentsTool(BaseTool):

    @property
    def name(self):
        return "search_documents"

    def __init__(self, retriever: BaseRetriever):
        self.retriever = retriever

    def execute(self,   request: ToolRequest,) -> ToolResult:
        pass

    #     document_request = cast(
    #         DocumentRequest,
    #         request.payload,
    #     )
    #     docs = self.retriever.retrieve(
    #     document_request.query
    # )
    #     ToolResult(
    #     tool=self.name,
    #     context=context,
    #     metadata=asdict(document_request),
    # )