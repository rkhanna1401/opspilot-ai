from dataclasses import dataclass
from typing import Any


@dataclass
class StepResult:
    """
    Responsibility
    --------------
    Represents the outcome of executing a single plan step.
    """

    step_id: str
    success: bool
    output: Any
    error: str | None = None