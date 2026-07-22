from app.domain.enums.tool_type import ToolType
from app.domain.enums.log_action import LogAction
from app.domain.models.tool_result import ToolResult
from app.domain.ports.base_kubernetes import BaseKubernetes
from app.domain.ports.base_tool import BaseTool
from app.domain.requests.tool_request import ToolRequest

from kubernetes.client.exceptions import ApiException


class LogsTool(BaseTool):
    """
    Responsibility
    --------------
    Retrieves application logs from Kubernetes.

    Why
    ---
    Separates log retrieval from Kubernetes resource inspection,
    keeping each tool focused on a single responsibility.

    Future
    ------
    Additional capabilities may include:

    - log search
    - follow
    - summarization
    - anomaly detection
    """

    def __init__(self, kubernetes: BaseKubernetes):
        self._kubernetes = kubernetes

    @property
    def name(self) -> ToolType:
        return ToolType.LOGS

   


    def execute(self, request: ToolRequest) -> ToolResult:
        """
        Execute a log retrieval request.

        Parameters
        ----------
        request:
            Wrapper containing the tool metadata and LogRequest payload.

        Returns
        -------
        ToolResult
            Retrieved pod logs or information explaining why logs
            are currently unavailable.
        """

        payload = request.payload

        match payload.action:

            case LogAction.TAIL:

                try:

                    logs = self._kubernetes.get_pod_logs(
                        pod_name=payload.pod,
                        namespace=payload.namespace,
                        container=payload.container,
                        tail_lines=payload.tail_lines,
                    )

                    return ToolResult.from_request(
                        tool=self.name,
                        request=request,
                        context=logs,
                    )

                except ApiException as ex:

                    #
                    # The pod exists but the container has not started yet
                    # (e.g. ImagePullBackOff, ErrImagePull).
                    #
                    body = ex.body or ""
                    if (
                        ex.status == 400
                        and "waiting to start" in body
                    ):
                        return ToolResult.from_request(
                            tool=self.name,
                            request=request,
                            context=None,
                            
                        )

                    raise

            case _:
                raise ValueError(
                    f"Unsupported log action: {payload.action}"
                )