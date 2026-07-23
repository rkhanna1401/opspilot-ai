from typing import cast

from app.domain.enums.cluster_health_action import ClusterHealthAction
from app.domain.enums.kubernetes_action import KubernetesAction
from app.domain.enums.tool_type import ToolType
from app.domain.models.tool_result import ToolResult
from app.domain.ports.base_tool import BaseTool
from app.domain.ports.base_kubernetes import BaseKubernetes
from app.domain.requests.cluster_health_request import ClusterHealthRequest
from app.domain.requests.kubernetes_request import KubernetesRequest
from app.domain.requests.tool_request import ToolRequest
from app.application.health.cluster_health_collector import ClusterHealthCollector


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
    def name(self) -> ToolType:
        return ToolType.KUBERNETES

    def __init__(self, kubernetes: BaseKubernetes):
        """
        Inject Kubernetes Port.

        Dependency Injection allows different
        implementations (Mock, Docker Desktop,
        K3s, AKS).
        """
        self.kubernetes = kubernetes
        self.collector = ClusterHealthCollector(
            kubernetes
        )



    def execute(
        self,
        request: ToolRequest,
    ) -> ToolResult:
        """
        Execute a Kubernetes operation.
        """

        k8s_request = cast(
            KubernetesRequest,
            request.payload,
        )

        action = k8s_request.action

        if action == KubernetesAction.GET_DEPLOYMENT:

            status = self.kubernetes.get_deployment_status(
                k8s_request.deployment,
                k8s_request.namespace,
            )

            return ToolResult.from_request(
                tool=self.name,
                context=status,
                request=k8s_request,
            )

        elif action == KubernetesAction.GET_PODS:

            pods = self.kubernetes.get_pods(
                k8s_request.namespace,
            )

            return ToolResult.from_request(
                tool=self.name,
                context=pods,
                request=k8s_request,
            )

        elif action == KubernetesAction.DESCRIBE_POD:
            # Use this only if your enum actually contains DESCRIBE_POD

            pod = self.kubernetes.describe_pod(
                k8s_request.pod,
                k8s_request.namespace,
            )

            return ToolResult.from_request(
                tool=self.name,
                context=pod,
                request=k8s_request,
            )

        elif action == KubernetesAction.GET_EVENTS:

            events = self.kubernetes.get_events(
                namespace=k8s_request.namespace,
                pod=k8s_request.pod,
            )

            return ToolResult.from_request(
                tool=self.name,
                context=events,
                request=k8s_request,
            )

        elif action == KubernetesAction.GET_NODES:

            nodes = self.kubernetes.get_nodes()

            return ToolResult.from_request(
                tool=self.name,
                context=nodes,
                request=k8s_request,
            )

        elif action == KubernetesAction.GET_NAMESPACES:

            namespaces = self.kubernetes.get_namespaces()

            return ToolResult.from_request(
                tool=self.name,
                context=namespaces,
                request=k8s_request,
            )
        
        elif action == ClusterHealthAction.CHECK_NODES:

            request = cast(
                ClusterHealthRequest,
                request.payload,
            )

            nodes = self.collector.collect_nodes()

            return ToolResult.from_request(
                tool=self.name,
                context=nodes,
                request=request,
            )

        elif action == ClusterHealthAction.CHECK_PODS:

            request = cast(
                ClusterHealthRequest,
                request.payload,
            )

            pods = self.collector.collect_pods(
                request.namespace,
            )

            return ToolResult.from_request(
                tool=self.name,
                context=pods,
                request=request,
            )

        elif action == ClusterHealthAction.CHECK_DEPLOYMENTS:

            request = cast(
                ClusterHealthRequest,
                request.payload,
            )

            deployments = self.collector.collect_deployments(
                request.namespace,
            )

            return ToolResult.from_request(
                tool=self.name,
                context=deployments,
                request=request,
            )

        elif action == ClusterHealthAction.CHECK_NAMESPACES:

            request = cast(
                ClusterHealthRequest,
                request.payload,
            )

            namespaces = self.collector.collect_namespaces()

            return ToolResult.from_request(
                tool=self.name,
                context=namespaces,
                request=request,
            )

        raise ValueError(
            f"Unsupported Kubernetes action: {action.value}"
        )