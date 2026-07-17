class InvestigationFormatter:

    @staticmethod
    def format(report):

        lines = []

        lines.append("=" * 70)
        lines.append(report.title)
        lines.append("=" * 70)

        lines.append("")
        lines.append("Status")
        lines.append("------")
        lines.append(report.status.value)

        lines.append("")
        lines.append("Summary")
        lines.append("-------")
        lines.append(report.summary)

        if report.findings:

            lines.append("")
            lines.append("Findings")
            lines.append("--------")

            for finding in report.findings:

                lines.append(f"• {finding}")

        if report.evidence:

            lines.append("")
            lines.append("Evidence")
            lines.append("--------")

            for evidence in report.evidence:

                lines.append(f"• {evidence}")

        if report.recommendations:

            lines.append("")
            lines.append("Recommendations")
            lines.append("----------------")

            for recommendation in report.recommendations:

                lines.append(f"• {recommendation}")

        return "\n".join(lines)