from app.domain.models.execution_plan import ExecutionPlan
from app.domain.models.plan_step import PlanStep
from app.application.execution.execution_engine import ExecutionEngine
from app.infrastructure.adapters.kubernetes_client import KubernetesClient
from app.tools.kubernetes_tool import KubernetesTool
from app.tools.tool_registry import ToolRegistry
from app.domain.enums.kubernetes_action import KubernetesAction
from app.domain.enums.tool_type import ToolType
from app.domain.requests.kubernetes_request import KubernetesRequest
from app.domain.requests.tool_request import ToolRequest
from app.presentations.formatters.result_formatter import ResultFormatter



tool_registry = ToolRegistry()
kubernetes_client = KubernetesClient()
kubernetes_tool = KubernetesTool(kubernetes_client)

tool_registry.register(kubernetes_tool)


plan = ExecutionPlan(
    goal="Verify nginx deployment",
    confidence=1.0,
    steps=[
        PlanStep(
            id="1",
            request=ToolRequest(
                tool=ToolType.KUBERNETES,
                action=KubernetesAction.GET_DEPLOYMENT,
                payload=KubernetesRequest(
                    action=KubernetesAction.GET_DEPLOYMENT,
                    namespace="default",
                    deployment="nginx",
                ),
            ),
            reason="Verify deployment status",
            depends_on=[],
        )
    ],
)

engine = ExecutionEngine(tool_registry)

result = engine.execute(plan)

print(ResultFormatter.format(result))