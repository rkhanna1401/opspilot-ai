from app.application.diagnosis.analyzers.base_analyzer import BaseAnalyzer
from app.domain.diagnosis.diagnosis import Diagnosis
from app.domain.diagnosis.diagnosis_category import DiagnosisCategory
from app.domain.diagnosis.evidence import Evidence
from app.domain.diagnosis.investigation_status import InvestigationStatus
from app.domain.enums.tool_type import ToolType
from app.domain.models.execution_result import ExecutionResult


class CrashLoopAnalyzer(BaseAnalyzer):
    """
    Responsibility
    --------------
    Detect Kubernetes CrashLoopBackOff failures.

    Why
    ---
    A CrashLoopBackOff indicates that the container starts but
    repeatedly crashes after startup.

    Future
    ------
    Could additionally inspect:
    - Restart count
    - Previous container logs
    - Probe failures
    """

    CRASH_KEYWORDS = [
        "CrashLoopBackOff",
        "Back-off restarting failed container",
        "Error: CrashLoopBackOff",
    ]

    def analyze(
        self,
        execution_result: ExecutionResult,
    ) -> Diagnosis | None:

        for result in execution_result.tool_results:

            if not result.success:
                continue

            if result.tool != ToolType.KUBERNETES:
                continue

            if result.metadata.get("action") != "get_events":
                continue

            for event in result.context:

                message = event.get("message") or ""

                if any(
                    keyword in message
                    for keyword in self.CRASH_KEYWORDS
                ):

                    return Diagnosis(
                        status=InvestigationStatus.CRITICAL,
                        category=DiagnosisCategory.CRASH_LOOP,
                        confidence=0.99,
                        root_cause=(
                            "Container repeatedly crashes after startup."
                        ),
                        impact=(
                            "The workload cannot become stable because the "
                            "container continuously exits."
                        ),
                        evidence=[
                            Evidence(
                                source="Kubernetes Events",
                                summary=message,
                                severity="critical",
                                raw=event,
                            )
                        ],
                        recommendations=[
                            "Inspect container logs.",
                            "Verify the application startup command.",
                            "Check environment variables.",
                            "Review recent deployments.",
                            "Verify readiness and liveness probes.",
                        ],
                        affected_resources=[
                            event.get("object")
                        ],
                    )

        return None