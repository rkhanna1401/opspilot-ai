from dataclasses import dataclass, field

from app.domain.models.execution_result import ExecutionResult
from app.domain.enums.investigation_status import InvestigationStatus


@dataclass
class InvestigationReport:
    """
    Final user-facing report generated after an investigation.
    """

    title: str = ""

    status: InvestigationStatus = InvestigationStatus.HEALTHY

    summary: str = ""

    findings: list[str] = field(default_factory=list)

    evidence: list[str] = field(default_factory=list)

    recommendations: list[str] = field(default_factory=list)

    execution_result: ExecutionResult | None = None