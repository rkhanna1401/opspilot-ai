from app.domain.models.execution_result import ExecutionResult


class ResultFormatter:
    """
    Responsibility
    --------------
    Formats an ExecutionResult for console output.
    """

    @staticmethod
    def format(result: ExecutionResult) -> str:

        lines = [
            "=" * 80,
            "EXECUTION RESULT",
            "=" * 80,
            f"Overall Success : {result.success}",
            "",
        ]

        for step in result.step_results:

            lines.append(f"Step {step.step_id}")
            lines.append(f"Status : {'SUCCESS' if step.success else 'FAILED'}")

            if step.success:

                tool_result = step.output

                lines.append("")
                lines.append(f"Tool : {tool_result.tool.value}")
                lines.append("")

                lines.append("Context")
                lines.append("-" * 20)

                context = tool_result.context

                if isinstance(context, str):

                    MAX_LINES = 20

                    context_lines = context.splitlines()

                    if len(context_lines) > MAX_LINES:
                        context = "\n".join(context_lines[:MAX_LINES])
                        context += "\n\n... (truncated)"

                    lines.append(context)

                elif isinstance(context, list):

                    for item in context:
                        lines.append(f"- {item}")

                elif isinstance(context, dict):

                    for key, value in context.items():
                        lines.append(f"{key:<20}: {value}")

                else:

                    lines.append(str(context))
            lines.append("-" * 80)

        return "\n".join(lines)