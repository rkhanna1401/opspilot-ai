from typing import cast

from app.domain.enums.tool_type import ToolType
from app.domain.models.tool_result import ToolResult
from app.domain.ports.base_kubernetes import BaseKubernetes
from app.domain.ports.base_tool import BaseTool
from app.domain.requests.log_request import LogRequest
from app.domain.requests.tool_request import ToolRequest


class SearchLogsTool(BaseTool):

    @property
    def name(self) -> ToolType:
        return ToolType.LOGS

    def __init__(
        self,
        kubernetes: BaseKubernetes,
    ):
        self.kubernetes = kubernetes

    def execute(
        self,
        request: ToolRequest,
    ) -> ToolResult:

        log_request = cast(
            LogRequest,
            request.payload,
        )

        pods = self.kubernetes.get_pods_by_deployment(
            deployment=log_request.deployment,
            namespace=log_request.namespace,
        )

        if not pods:
            raise ValueError(
                f"No pods found for deployment "
                f"{log_request.deployment}"
            )

        logs = self.kubernetes.get_pod_logs(
            pod_name=pods[0],
            namespace=log_request.namespace,
            tail_lines=log_request.tail_lines,
        )

        return ToolResult.from_request(
            tool=self.name,
            context=logs,
            request=log_request,
        )