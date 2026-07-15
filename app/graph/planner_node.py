from app.domain.ports.base_planner import BasePlanner
from app.graph.rag_state import RAGState


class PlannerNode:
    """
    Executes the planning phase.

    Responsibility:
        Convert a user question into an execution plan.

    Why does this exist?

        The Planner decides which tools should be executed.

        Initially this is rule-based.

        Later it will use an LLM.
    """

    def __init__(self, planner: BasePlanner):
        self._planner = planner

    def __call__(self, state):

        state["execution_plan"] = self._planner.create_plan(
            state["question"]
        )

        return state
    
    