from dataclasses import dataclass, field


@dataclass(slots=True)
class RootCauseAnalysis:
    """
    Responsibility
    --------------
    Represents the final analysis produced by OpsPilot.

    Why
    ---
    Encapsulates the findings generated after executing an
    investigation plan.

    Future
    ------
    Can be extended with:
    - remediation_steps
    - references
    - related_incidents
    - affected_services
    """

    summary: str

    probable_root_cause: str

    supporting_evidence: list[str] = field(default_factory=list)

    recommendations: list[str] = field(default_factory=list)

    confidence: float = 0.0