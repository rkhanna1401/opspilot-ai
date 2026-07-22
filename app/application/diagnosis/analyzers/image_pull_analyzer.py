from app.application.diagnosis.analyzers.base_analyzer import BaseAnalyzer
from app.domain.diagnosis.diagnosis import Diagnosis
from app.domain.diagnosis.diagnosis_category import DiagnosisCategory
from app.domain.diagnosis.evidence import Evidence
from app.domain.diagnosis.investigation_status import InvestigationStatus
from app.domain.models.execution_result import ExecutionResult
from app.domain.enums.tool_type import ToolType


class ImagePullAnalyzer(BaseAnalyzer):
    """
    Responsibility
    --------------
    Detects container image pull failures from Kubernetes investigation
    results.

    Why
    ---
    Image pull failures are one of the most common Kubernetes deployment
    problems. This analyzer inspects Kubernetes events for known indicators
    such as ImagePullBackOff, ErrImagePull and manifest errors and converts
    them into a structured Diagnosis.

    Future
    ------
    May support:
    - Private registry authentication failures
    - Image digest validation
    - Image signature verification
    - Registry connectivity issues
    """

    _KEYWORDS = (
    "ImagePullBackOff",
    "ErrImagePull",
    "BackOff",
    "Back-off pulling image",
    "Failed to pull image",
    "manifest unknown",
    "pull access denied",
    "repository does not exist",
)

    def analyze(
        self,
        execution_result: ExecutionResult,
    ) -> Diagnosis | None:
        """
        Analyze execution results for image pull failures.

        Parameters
        ----------
        execution_result:
            Aggregated results produced by the Execution Engine.

        Returns
        -------
        Diagnosis | None
            A Diagnosis if an image pull failure is detected,
            otherwise None.
        """

        for result in execution_result.tool_results:

            if result.tool != ToolType.KUBERNETES:
                continue

            if not isinstance(result.context, list):
                continue

            for event in result.context:

                message = str(event.get("message", ""))
                reason = str(event.get("reason", ""))

                if self._matches(reason, message):

                    return Diagnosis(
                        status=InvestigationStatus.CRITICAL,
                        category=DiagnosisCategory.IMAGE_PULL_FAILURE,
                        confidence=0.99,
                        root_cause=(
                            "Kubernetes could not pull the configured "
                            "container image."
                        ),
                        impact=(
                            "The workload cannot start because the "
                            "container image is unavailable."
                        ),
                        evidence=[
                            Evidence(
                                source="Kubernetes Events",
                                summary=message,
                                severity="Critical",
                                raw=event,
                            )
                        ],
                        recommendations=[
                            "Verify the container image name.",
                            "Verify the image tag.",
                            "Ensure the image exists in the registry.",
                            "Verify registry authentication if using a private registry.",
                        ],
                        affected_resources=[
                            event.get("object", "Unknown")
                        ],
                    )

        return None

    def _matches(
        self,
        reason: str,
        message: str,
    ) -> bool:
        """
        Determine whether an event represents an image pull failure.

        Parameters
        ----------
        reason:
            Kubernetes event reason.

        message:
            Kubernetes event message.

        Returns
        -------
        bool
            True if the event matches known image pull failure
            signatures.
        """

        text = f"{reason} {message}"

        return any(
            keyword in text
            for keyword in self._KEYWORDS
        )