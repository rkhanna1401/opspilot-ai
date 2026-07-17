from app.domain.models.execution_result import ExecutionResult
from app.domain.enums.investigation_status import InvestigationStatus
from app.domain.models.investigation_report import InvestigationReport


class InvestigationReportGenerator:

    def generate(
        self,
        title: str,
        execution_result: ExecutionResult,
    ) -> InvestigationReport:

        report = InvestigationReport(
            title=title,
            execution_result=execution_result,
        )

        #
        # Failures
        #

        failures = [
            result
            for result in execution_result.tool_results
            if not result.success
        ]

        if failures:

            report.status = InvestigationStatus.CRITICAL

            error_text = "\n".join(
                failure.error or ""
                for failure in failures
            )

            if (
                "Connection refused" in error_text
                or "Failed to establish a new connection" in error_text
                or "Max retries exceeded" in error_text
            ):

                report.summary = (
                    "Unable to communicate with the Kubernetes API server."
                )

                report.recommendations.extend(
                    [
                        "Verify the Kubernetes cluster is running.",
                        "Check the kubeconfig configuration.",
                        "Verify connectivity to the Kubernetes API server.",
                        "Run 'kubectl cluster-info'.",
                        "Run 'kubectl get nodes'.",
                    ]
                )

            else:

                report.summary = (
                    "OpsPilot detected one or more failures during investigation."
                )

                report.recommendations.extend(
                    [
                        "Review the reported errors.",
                        "Verify infrastructure availability.",
                        "Retry the investigation.",
                    ]
                )

            for failure in failures:

                report.findings.append(
                    f"{failure.tool.value} execution failed."
                )

                if failure.error:

                    report.evidence.append(
                        failure.error
                    )

            return report