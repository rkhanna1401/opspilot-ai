from abc import ABC, abstractmethod

from app.domain.models.tool_result import ToolResult
from app.domain.requests.tool_request import ToolRequest
from app.domain.enums.tool_type import ToolType


class BaseTool(ABC):

    @property
    @abstractmethod
    def name(self) -> ToolType:
        ...

    @abstractmethod
    def execute(
        self,
        request: ToolRequest,
    ) -> ToolResult:
        ...