import traceback
from dataclasses import replace
from app.domain.enums.kubernetes_action import KubernetesAction
from app.domain.enums.tool_type import ToolType
from app.domain.models.execution_context import ExecutionContext
from app.domain.models.execution_plan import ExecutionPlan
from app.domain.models.execution_result import ExecutionResult
from app.domain.models.plan_step import PlanStep
from app.domain.models.tool_result import ToolResult
from app.domain.requests.log_request import LogRequest
from app.domain.requests.tool_request import ToolRequest
from app.tools.tool_registry import ToolRegistry


class ExecutionEngine:
    """
    Responsibility
    --------------
    Executes an ExecutionPlan by invoking the appropriate tools.

    Why
    ---
    Separates execution from planning. The planner decides
    what should be executed, while the execution engine
    coordinates how it is executed.

    Future
    ------
    - Parallel execution
    - Retry policies
    - Timeouts
    - Dependency resolution
    - Human approvals
    - Re-planning
    """

    def __init__(
        self,
        tool_registry: ToolRegistry, 
    ):
        self._tool_registry = tool_registry
        self._context = ExecutionContext()

    def execute(
        self,
        plan: ExecutionPlan,
    ) -> ExecutionResult:
        """
        Execute every step in an execution plan.
        """

        tool_results: list[ToolResult] = []

        for step in plan.steps:
            result = self._execute_step(step)
            tool_results.append(result)

        return ExecutionResult(
            plan=plan,
            tool_results=tool_results,
            success=all(
                result.success
                for result in tool_results
            ),
        )

    def _execute_step(
        self,
        step: PlanStep,
    ) -> ToolResult:
        """
        Execute a single plan step.

        Always returns a ToolResult.
        Tool failures never stop the investigation.
        """

        

        try:
            tool = self._get_tool(
            step.request.tool
        )
            request = self._hydrate_request(step.request)
            result = tool.execute(
                request
            )
            self._update_context(request, result)
            print(f"\nSTEP {step.id} SUCCESS")
            print("-" * 80)
            print(f"Tool   : {step.request.tool.value}")
            print(f"Action : {step.request.action.value}")

            return result

        except Exception as ex:

            print(f"\nSTEP {step.id} FAILED")
            print("-" * 80)
            print(f"Tool   : {step.request.tool.value}")
            print(f"Action : {step.request.action.value}")
            print(f"Error  : {ex}")

            return ToolResult.failed(
                request=step.request,
                error=str(ex),
                traceback=traceback.format_exc(),
            )

    def _get_tool(
        self,
        tool_type: ToolType,
    ):
        """
        Retrieve a tool from the registry.
        """

        tool = self._tool_registry.get(
            tool_type
        )

        if tool is None:
            raise ValueError(
                f"{tool_type.value} is not registered."
            )

        return tool
    

    def _update_context_from_pods(
    self,
    result: ToolResult,
):
        """
        Update the execution context using discovered pod information.
        """

        pods = result.context

        if not pods:
            return

        #
        # Prefer unhealthy pods.
        #
        unhealthy = [
            pod
            for pod in pods
            if pod["phase"] != "Running"
        ]

        selected = unhealthy[0] if unhealthy else pods[0]

        self._context.pod = selected["name"]
        print(f"[ExecutionContext] Selected pod: {selected['name']}")


    def _hydrate_request(
    self,
    request: ToolRequest,
) -> ToolRequest:
        """
        Populate runtime values discovered during previous execution steps.
        """

        payload = request.payload

        if (
            isinstance(payload, LogRequest)
            and payload.pod is None
            and self._context.pod is not None
        ):

            payload = replace(
                payload,
                pod=self._context.pod,
            )

            return ToolRequest(
                tool=request.tool,
                action=request.action,
                payload=payload,
            )
        print(f"[Hydration] Using pod: {self._context.pod}")
        return request

    def _update_context(
    self,
    request: ToolRequest,
    result: ToolResult,
) -> None:
        """
        Update the execution context using successful tool results.
        """

        if not result.success:
            return

        if (
            request.tool == ToolType.KUBERNETES
            and request.action == KubernetesAction.GET_PODS
        ):
            self._update_context_from_pods(result)