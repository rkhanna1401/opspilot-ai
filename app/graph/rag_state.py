from typing import TypedDict
from app.domain.models.execution_plan import ExecutionPlan
from app.domain.models.execution_result import ExecutionResult
from app.domain.models.root_cause_analysis import RootCauseAnalysis


class RAGState(TypedDict):
    question: str
    answer: str
    planner_trace: list[str]
    execution_plan: ExecutionPlan | None = None
    execution_result: ExecutionResult | None = None
    root_cause_analysis: RootCauseAnalysis | None
