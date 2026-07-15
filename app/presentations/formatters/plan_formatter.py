from app.domain.models.execution_plan import ExecutionPlan
from dataclasses import asdict

class PlanFormatter:
    """
    Responsibility
    --------------
    Formats an ExecutionPlan for console output.
    """
    

    @staticmethod
    def format(plan: ExecutionPlan) -> str:

        lines = [
            "=" * 80,
            "EXECUTION PLAN",
            "=" * 80,
            f"Goal       : {plan.goal}",
            f"Confidence : {plan.confidence:.2f}",
            "",
            "Steps",
            "-" * 80,
        ]

        for step in plan.steps:
            tool = step.request.tool
            action = step.request.action
            payload = step.request.payload
            
            lines.extend(
                [
                    f"[{step.id}]",
                    f"Tool       : {tool.value}",
                    f"Action     : {action.value}",
                    f"Depends On : {step.depends_on or '-'}",
                    "",
                    "Request",
                    "-" * 20,
                ]
            )

            for key, value in asdict(payload).items():
                if hasattr(value, "value"):
                    value = value.value

                lines.append(f"{key:<15}: {value}")

            lines.extend(
                [
                    "",
                    f"Reason : {step.reason}",
                    "-" * 80,
                ]
            )

        return "\n".join(lines)