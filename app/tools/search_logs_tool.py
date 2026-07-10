from app.core.ports.base_tool import BaseTool
from app.models.tool_result import ToolResult


class SearchLogsTool(BaseTool):

    @property
    def name(self):
        return "search_logs"

    def execute(self,action: str,input: dict) -> ToolResult:

        if action != "search_logs":
            raise ValueError(f"Unsupported action: {action}")

        return ToolResult(
            tool=self.name,
            context="""
    ERROR:
    java.lang.OutOfMemoryError

    Pod:
    payment-service-7f45dd

    Namespace:
    production

    Timestamp:
    2026-07-06 12:30 UTC
    """,
            metadata={
                "namespace": "production",
                "pod": "payment-service-7f45dd",
            },
        )