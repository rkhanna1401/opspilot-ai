from app.domain.enums.log_action import LogAction
from app.domain.enums.tool_type import ToolType
from app.domain.models.execution_result import ExecutionResult
from app.domain.models.step_result import StepResult
from app.domain.requests.log_request import LogRequest
from app.domain.requests.tool_request import ToolRequest
from app.infrastructure.adapters.kubernetes_client import KubernetesClient
from app.presentations.formatters.result_formatter import ResultFormatter
from app.tools.search_logs_tool import SearchLogsTool
from app.tools.tool_registry import ToolRegistry


tool_registry = ToolRegistry()

client = KubernetesClient()

tool_registry.register(
    SearchLogsTool(client)
)

request = ToolRequest(
    tool=ToolType.LOGS,
    action=LogAction.SEARCH_LOGS,
    payload=LogRequest(
        action=LogAction.SEARCH_LOGS,
        namespace="default",
        deployment="nginx",
        tail_lines=50,
    ),
)

tool = tool_registry.get(
    ToolType.LOGS
)

result = tool.execute(request)

execution_result = ExecutionResult(
    plan=None,           # or a dummy plan if your model requires it
    step_results=[
        StepResult(
            step_id="1",
            success=True,
            output=result,
            error=None,
        )
    ],
    success=True,
)

print(ResultFormatter.format(execution_result))