from app.domain.models.execution_plan import ExecutionPlan
from app.domain.models.plan_step import PlanStep
from app.execution.execution_engine import ExecutionEngine
from app.langchain.adapters.kubernetes_client import KubernetesClient
from app.tools.kubernetes_tool import KubernetesTool
from app.tools.search_logs_tool import SearchLogsTool
from app.tools.tool_registry import ToolRegistry


tool_registry = ToolRegistry()
kubernetes_client = KubernetesClient()
kubernetes_tool = KubernetesTool(kubernetes_client)

tool_registry.register(kubernetes_tool)


plan = ExecutionPlan(
    goal="Verify nginx deployment",
    steps=[
        PlanStep(
            id="1",
            tool="kubernetes",
            action="get_deployment",
            input={
                "name": "nginx",
                "namespace": "default",
            },
        )
    ],
)

engine = ExecutionEngine(tool_registry)

result = engine.execute(plan)

print(result)