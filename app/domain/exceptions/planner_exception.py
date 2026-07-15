"""
Planner exception.

Responsibility
--------------
Represents errors encountered while generating or parsing an execution plan.

Why
---
Provides a dedicated exception type for planner-related failures so callers
can distinguish planning errors from infrastructure or tool execution errors.

Future
------
May be extended into specialized exceptions such as:
- InvalidPlanException
- PlannerTimeoutException
- PlannerResponseException
- PlannerValidationException
"""


class PlannerException(Exception):
    """
    Exception raised when the planner cannot generate a valid execution plan.
    """

    def __init__(self, message: str):
        super().__init__(message)