from dataclasses import asdict
from multiprocessing import context
from typing import cast

from app.domain.enums.tool_type import ToolType
from app.domain.models.tool_result import ToolResult
from app.domain.ports.base_tool import BaseTool
from app.domain.ports.base_retriever import BaseRetriever
from app.domain.requests.document_request import DocumentRequest
from app.domain.requests.tool_request import ToolRequest

# Responsible ONLY for retrieving knowledge.

# It does not call OpenAI.

# It only returns context.
class SearchDocumentsTool(BaseTool):

    @property
    def name(self) -> ToolType:
        return ToolType.DOCUMENTS

    def __init__(self, retriever: BaseRetriever):
        self.retriever = retriever

    def execute(self,request: ToolRequest) -> ToolResult:

        request = cast(
            DocumentRequest,
            request.payload,
        )

        documents = self.retriever.retrieve(
            request.query,
        )

        return ToolResult.from_request(
            tool=self.name,
            context=documents,
            request=request,
        )