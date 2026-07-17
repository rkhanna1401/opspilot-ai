from dataclasses import dataclass, field

from app.domain.models.execution_plan import ExecutionPlan
from app.domain.models.tool_result import ToolResult


@dataclass(slots=True)
class ExecutionResult:
    """
    Responsibility
    --------------
    Represents the outcome of executing an execution plan.
    """

    plan: ExecutionPlan

    tool_results: list[ToolResult] = field(default_factory=list)

    success: bool = True