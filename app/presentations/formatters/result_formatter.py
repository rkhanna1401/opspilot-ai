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

        for index, tool_result in enumerate(result.tool_results, start=1):

            lines.append(f"Step {index}")
            lines.append(
                f"Status : {'SUCCESS' if tool_result.success else 'FAILED'}"
            )

            lines.append("")
            lines.append(f"Tool : {tool_result.tool.value}")
            lines.append("")

            if not tool_result.success:
                lines.append("Error")
                lines.append("-" * 20)
                lines.append(tool_result.error or "Unknown error")
                lines.append("-" * 80)
                continue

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