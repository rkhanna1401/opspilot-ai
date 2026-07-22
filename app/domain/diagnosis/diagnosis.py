from dataclasses import dataclass, field

from app.domain.diagnosis.diagnosis_category import DiagnosisCategory
from app.domain.diagnosis.evidence import Evidence
from app.domain.diagnosis.investigation_status import InvestigationStatus


@dataclass(frozen=True, slots=True)
class Diagnosis:

    status: InvestigationStatus

    category: DiagnosisCategory

    confidence: float

    root_cause: str

    impact: str

    evidence: list[Evidence] = field(default_factory=list)

    recommendations: list[str] = field(default_factory=list)

    affected_resources: list[str] = field(default_factory=list)


    def __str__(self) -> str:
        """
        Return a human-readable representation of the diagnosis.
        """

        lines = [
            "=" * 80,
            "DIAGNOSIS",
            "=" * 80,
            f"Status       : {self.status.value}",
            f"Category     : {self.category.value}",
            f"Confidence   : {self.confidence:.2f}",
            "",
            "Root Cause",
            "----------",
            self.root_cause,
            "",
            "Impact",
            "------",
            self.impact,
            "",
            "Evidence",
            "--------",
        ]

        if self.evidence:
            for item in self.evidence:
                lines.append(f"• {item.summary}")
        else:
            lines.append("None")

        lines.extend([
            "",
            "Recommendations",
            "---------------",
        ])

        if self.recommendations:
            for recommendation in self.recommendations:
                lines.append(f"• {recommendation}")
        else:
            lines.append("None")

        return "\n".join(lines)