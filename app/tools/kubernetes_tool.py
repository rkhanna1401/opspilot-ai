from app.core.ports.base_tool import BaseTool
from app.core.ports.base_kubernetes import BaseKubernetes
from app.models.tool_result import ToolResult


class KubernetesTool(BaseTool):
    """
    Tool responsible for interacting with Kubernetes.

    Responsibility:
        Execute Kubernetes operations required by agents.

    Why does this exist?

        Agents should never communicate directly with the
        Kubernetes Adapter.

        The Tool acts as the business layer between
        Nodes and Kubernetes.

    Future:
        This tool will support:

        - Deployment verification
        - Pod inspection
        - Rollout verification
        - Node health
        - Event collection
    """

    @property
    def name(self):
        return "kubernetes"

    def __init__(self, kubernetes: BaseKubernetes):
        """
        Inject Kubernetes Port.

        Dependency Injection allows different
        implementations (Mock, Docker Desktop,
        K3s, AKS).
        """
        self.kubernetes = kubernetes

    def execute(
    self,
    action: str,
    input: dict,
) -> ToolResult:

        deployment = input["name"]
        namespace = input["namespace"]

        if action == "get_deployment":

            status = self.kubernetes.get_deployment_status(
                deployment,
                namespace,
            )

            return ToolResult(
                tool=self.name,
                context=status,
                metadata=input,
            )

        elif action == "get_pods":

            pods = self.kubernetes.get_pods(
                namespace,
            )

            return ToolResult(
                tool=self.name,
                context=pods,
                metadata=input,
            )
        
        elif action == "describe_pods":

            self.kubernetes.describe_pod(
                pods,
                namespace,
            )

            return ToolResult(
                tool=self.name,
                context=pods,
                metadata=input,
            )
        
        elif action == "get_events":

            self.kubernetes.get_events(
                namespace,
            )

            return ToolResult(
                tool=self.name,
                context=namespace,
                metadata=input,
            )
        
        elif action == "get_nodes":

            self.kubernetes.get_nodes()

            return ToolResult(
                tool=self.name,
                context=pods,
                metadata=input,
            )

    