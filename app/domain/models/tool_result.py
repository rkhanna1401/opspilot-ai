from dataclasses import asdict, dataclass, field
from typing import Any

from app.domain.enums.tool_type import ToolType
from app.domain.requests.base_request import BaseRequest


@dataclass(slots=True)
class ToolResult:
    """
    Responsibility
    --------------
    Represents the result returned by a tool execution.

    Why
    ---
    Provides a common contract between tools and the
    Execution Engine.

    Future
    ------
    - execution_time
    - warnings
    - attachments
    """
    
    tool: ToolType

    success: bool

    context: Any

    error: str | None = None

    traceback: str | None = None

    metadata: dict = field(default_factory=dict)

    @classmethod
    def from_request(
        cls,
        tool: ToolType,
        context,
        request: BaseRequest,
    ):

        metadata = {
            key: (
                value.value if hasattr(value, "value") else value
            )
            for key, value in asdict(request).items()
        }

        return cls(
            tool=tool,
            success=True,
            context=context,
            metadata=metadata,
        )
    
    @classmethod
    def failed(
        cls,
        request: BaseRequest,
        error: str,
        traceback: str,
    ):
        metadata = {
            key: (
                value.value if hasattr(value, "value") else value
            )
            for key, value in asdict(request).items()
        }

        return cls(
            tool=request.tool,
            success=False,
            context=None,
            error=error,
            traceback=traceback,
            metadata=metadata,
        )