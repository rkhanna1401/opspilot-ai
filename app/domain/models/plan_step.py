from dataclasses import dataclass, field
from app.domain.requests.tool_request import ToolRequest


@dataclass
class PlanStep:
    """
    Responsibility
    --------------
    Represents a single executable step in an execution plan.

    Why
    ---
    The planner decomposes a user's request into a sequence of
    executable steps. Each step maps to a tool invocation.

    Future
    ------
    May support:
    - retry policy
    - timeout
    - approval requirements
    - conditional execution
    - parallel execution groups
    """

    id: str
    request: ToolRequest
    reason: str = ""
    depends_on: list[str] = field(default_factory=list)


    def __str__(self) -> str:
        return (
            f"Step {self.id}\n"
            f"  Tool       : {self.tool}\n"
            f"  Action     : {self.action}\n"
            f"  Input      : {self.input}\n"
            f"  Depends On : {self.depends_on or 'None'}\n"
            f"  Reason     : {self.reason}"
        )