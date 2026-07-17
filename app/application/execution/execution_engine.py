import traceback

from app.domain.enums.tool_type import ToolType
from app.domain.models.execution_plan import ExecutionPlan
from app.domain.models.execution_result import ExecutionResult
from app.domain.models.plan_step import PlanStep
from app.domain.models.tool_result import ToolResult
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

            result = tool.execute(
                step.request
            )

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