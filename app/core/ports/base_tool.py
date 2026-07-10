from abc import ABC, abstractmethod

from app.models.tool_result import ToolResult


class BaseTool(ABC):

    @property
    @abstractmethod
    def name(self) -> str:
        pass

    @abstractmethod
    def execute(
        self,
        action: str,
        input: dict,
    ) -> ToolResult:
        """
        Execute a tool action.
    """