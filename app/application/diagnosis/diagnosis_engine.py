from app.application.diagnosis.analyzers.base_analyzer import BaseAnalyzer
from app.domain.diagnosis.diagnosis import Diagnosis
from app.domain.diagnosis.diagnosis_category import DiagnosisCategory
from app.domain.diagnosis.investigation_status import InvestigationStatus
from app.domain.models.execution_result import ExecutionResult


class DiagnosisEngine:
    """
    Responsibility
    --------------
    Coordinates all registered analyzers to determine the most likely
    root cause of an investigation.

    Why
    ---
    The Diagnosis Engine acts as the central intelligence layer of
    OpsPilot.

    Rather than embedding Kubernetes-specific logic directly into the
    reporting layer, it delegates investigation to specialized analyzers.

    Each analyzer is responsible for detecting exactly one failure type.

    Future
    ------
    May support:

    - Analyzer priorities
    - Confidence-based ranking
    - Multiple simultaneous diagnoses
    - AI-assisted diagnosis
    - Plugin-based analyzer discovery
    """

    def __init__(
        self,
        analyzers: list[BaseAnalyzer],
    ) -> None:
        self._analyzers = analyzers

    def diagnose(
        self,
        execution_result: ExecutionResult,
    ) -> Diagnosis:
        """
        Produce a diagnosis from collected investigation evidence.

        Parameters
        ----------
        execution_result:
            Results produced by the Execution Engine.

        Returns
        -------
        Diagnosis
            The first matching diagnosis returned by the registered
            analyzers.

            If no analyzer identifies a known failure pattern,
            an UNKNOWN diagnosis is returned.
        """

        for analyzer in self._analyzers:

            diagnosis = analyzer.analyze(
                execution_result
            )

            if diagnosis is not None:
                return diagnosis

        return Diagnosis(
            status=InvestigationStatus.UNKNOWN,
            category=DiagnosisCategory.UNKNOWN,
            confidence=0.0,
            root_cause=(
                "OpsPilot could not determine the root cause."
            ),
            impact=(
                "Additional investigation is required."
            ),
            evidence=[],
            recommendations=[
                "Inspect Kubernetes events.",
                "Inspect application logs.",
                "Consult service runbooks.",
            ],
            affected_resources=[],
        )