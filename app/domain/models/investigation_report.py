from dataclasses import dataclass

from app.domain.enums.investigation_status import InvestigationStatus
from app.domain.models.execution_result import ExecutionResult
from app.domain.models.root_cause_analysis import RootCauseAnalysis


@dataclass(slots=True)
class InvestigationReport:
    """
    Final domain object returned after an investigation.
    """

    title: str

    status: InvestigationStatus

    summary: str

    root_cause_analysis: RootCauseAnalysis

    execution_result: ExecutionResult | None = None