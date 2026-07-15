from app.domain.models.root_cause_analysis import RootCauseAnalysis


class RootCauseFormatter:
    """
    Responsibility
    --------------
    Formats a RootCauseAnalysis for console output.
    """

    @staticmethod
    def format(rca: RootCauseAnalysis) -> str:

        lines = [
            "=" * 80,
            "ROOT CAUSE ANALYSIS",
            "=" * 80,
            "",
            "Summary",
            "-" * 20,
            rca.summary,
            "",
            "Probable Root Cause",
            "-" * 20,
            rca.probable_root_cause,
            "",
            "Supporting Evidence",
            "-" * 20,
        ]

        if rca.supporting_evidence:
            for evidence in rca.supporting_evidence:
                lines.append(f"• {evidence}")
        else:
            lines.append("None")

        lines.extend([
            "",
            "Recommendations",
            "-" * 20,
        ])

        if rca.recommendations:
            for i, recommendation in enumerate(
                rca.recommendations,
                start=1,
            ):
                lines.append(
                    f"{i}. {recommendation}"
                )
        else:
            lines.append("None")

        lines.extend([
            "",
            f"Confidence : {rca.confidence:.2f}",
            "=" * 80,
        ])

        return "\n".join(lines)