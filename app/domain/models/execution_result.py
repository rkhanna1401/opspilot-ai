from dataclasses import dataclass, field

from app.domain.models.execution_plan import ExecutionPlan
from app.domain.models.step_result import StepResult


@dataclass
class ExecutionResult:
    """
    Responsibility
    --------------
    Represents the result of executing an execution plan.
    """

    plan: ExecutionPlan
    step_results: list[StepResult] = field(default_factory=list)
    success: bool = True