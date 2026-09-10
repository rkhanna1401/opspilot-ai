class InvestigationFormatter:

    @staticmethod
    def format(report):

        rca = report.root_cause_analysis

        lines = [
            "=" * 70,
            report.title,
            "=" * 70,
            "",
            "Status",
            "------",
            report.status.value,
            "",
            "Summary",
            "-------",
            report.summary,
        ]

        if rca.probable_root_cause:
            lines.extend([
                "",
                "Root Cause",
                "----------",
                rca.probable_root_cause,
            ])

        if rca.supporting_evidence:
            lines.extend([
                "",
                "Evidence",
                "--------",
            ])

            for evidence in rca.supporting_evidence:
                lines.append(f"• {evidence}")

        if rca.recommendations:
            lines.extend([
                "",
                "Recommendations",
                "---------------",
            ])

            for recommendation in rca.recommendations:
                lines.append(f"• {recommendation}")

        return "\n".join(lines)