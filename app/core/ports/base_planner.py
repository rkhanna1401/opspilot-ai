from abc import ABC, abstractmethod
from app.domain.models.execution_plan import ExecutionPlan

class BasePlanner(ABC):

    @abstractmethod
    def create_plan(self, user_query: str) -> ExecutionPlan:
        """Generate an execution plan for the user request."""
        pass