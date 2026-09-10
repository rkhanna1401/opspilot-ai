from typing import Annotated, TypedDict
from langchain_core.messages import BaseMessage
from app.domain.models.execution_plan import ExecutionPlan
from app.domain.models.execution_result import ExecutionResult
from app.domain.models.root_cause_analysis import RootCauseAnalysis
from langgraph.graph.message import add_messages

class RAGState(TypedDict):
    question: str
    messages: Annotated[list[BaseMessage], add_messages]
    planner_trace: list[str]

    execution_plan: ExecutionPlan | None
    execution_result: ExecutionResult | None
    root_cause_analysis: RootCauseAnalysis | None

