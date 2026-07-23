from kubernetes import client, config

from app.core.config.settings import settings
from app.domain.ports.base_kubernetes import BaseKubernetes


class KubernetesClient(BaseKubernetes):
    """
    Adapter over the Kubernetes Python SDK.

    Responsibility:
        Translate OpsPilot requests into Kubernetes API calls.

    Why does this exist?

        The Kubernetes SDK is an external dependency.

        This adapter isolates the SDK from the rest of the
        application, following the Ports & Adapters architecture.

    Future:
        Support multiple clusters and cloud providers such as:

        - K3s
        - AKS
        - EKS
        - GKE
    """

    def __init__(self):
        """
        Initialize Kubernetes client.

        Current:
            Uses kubeconfig.

        Future:
            In-cluster configuration will also be supported.
        """

        config.load_kube_config(
            config_file=settings.KUBECONFIG or None
        )

        self.apps = client.AppsV1Api()

        self.core = client.CoreV1Api()

        self.networking = client.NetworkingV1Api()

        self.batch = client.BatchV1Api()



    def get_deployment_status(self,deployment: str,namespace: str) -> str:
        """
        Query Kubernetes Deployment status.

        Returns:
            success
            failed
            progressing
        """

        deployment = self.apps.read_namespaced_deployment(
            name=deployment,
            namespace=namespace,
        )

        desired = deployment.spec.replicas
        available = deployment.status.available_replicas or 0

        if available == desired:
            return "success"

        return "progressing"
    

    def get_pods(self, namespace: str):
        """
        Return all pods in the given namespace.
        """

        pods = self.core.list_namespaced_pod(namespace)

        return [
            {
                "name": pod.metadata.name,
                "phase": pod.status.phase,
                "node": pod.spec.node_name,
            }
            for pod in pods.items
        ]
    
    def describe_pod(self,pod_name: str, namespace: str):
        """
        Return detailed information about a pod.
        """

        pod = self.core.read_namespaced_pod(
            name=pod_name,
            namespace=namespace,
        )

        return {
            "name": pod.metadata.name,
            "namespace": pod.metadata.namespace,
            "phase": pod.status.phase,
            "node": pod.spec.node_name,
            "pod_ip": pod.status.pod_ip,
            "host_ip": pod.status.host_ip,
        }
    

    def get_nodes(self):
        """
        Return all cluster nodes.
        """

        nodes = self.core.list_node()

        return [
            {
                "name": node.metadata.name,
                "status": node.status.conditions[-1].type,
            }
            for node in nodes.items
        ]
    

    def get_namespaces(self):
        """
        Return all namespaces.
        """

        namespaces = self.core.list_namespace()

        return [
            ns.metadata.name
            for ns in namespaces.items
        ]
    

    def get_events(
    self,
    namespace: str,
    pod: str | None = None,
):
        """
        Return Kubernetes events.

        If a pod is supplied, only events for that pod are returned.
        """

        if pod:

            events = self.core.list_namespaced_event(
                namespace=namespace,
                field_selector=f"involvedObject.name={pod}",
            )

        else:

            events = self.core.list_namespaced_event(
                namespace=namespace,
            )

        return [
            {
                "reason": event.reason,
                "message": event.message,
                "type": event.type,
                "object": event.involved_object.name,
            }
            for event in events.items
        ]
    
    def rollout_status(self, deployment: str, namespace: str):
        """
        Return rollout status.
        """

        deployment = self.apps.read_namespaced_deployment(
            deployment,
            namespace,
        )

        desired = deployment.spec.replicas
        available = deployment.status.available_replicas or 0

        if desired == available:
            return "completed"

        return "progressing"
    
    def get_pod_logs(self,pod_name: str,namespace: str,container=None,tail_lines: int = 200) -> str:
        """
        Return recent logs for a pod.
        """
        logs = self.core.read_namespaced_pod_log(
        name=pod_name,
        namespace=namespace,
        tail_lines=tail_lines,
    )

        if isinstance(logs, bytes):
            logs = logs.decode("utf-8")

        return logs

    def get_pods_by_deployment(self,deployment: str,namespace: str) -> list[str]:
        """
        Return pod names for a deployment.

        Assumes the deployment label is app=<deployment>.
        """

        pods = self.core.list_namespaced_pod(
            namespace=namespace,
            label_selector=f"app={deployment}",
        )

        return [
            pod.metadata.name
            for pod in pods.items
        ]
    
    def get_nodes(self) -> list[dict]:
        """
        Retrieve all Kubernetes nodes.

        Returns
        -------
        list[dict]
            Basic information about every node in the cluster.
        """
        nodes = self.core.list_node().items

        return [
            {
                "name": node.metadata.name,
                "ready": any(
                    condition.type == "Ready"
                    and condition.status == "True"
                    for condition in node.status.conditions
                ),
                "conditions": [
                    {
                        "type": condition.type,
                        "status": condition.status,
                    }
                    for condition in node.status.conditions
                ],
            }
            for node in nodes
        ]
    
    def get_deployments(
    self,
    namespace: str | None = None,
) -> list[dict]:
            """
            Retrieve Kubernetes deployments.

            Parameters
            ----------
            namespace : str | None
                Namespace to query. If None, returns deployments
                across all namespaces.

            Returns
            -------
            list[dict]
                Deployment information.
            """

            if namespace:
                deployments = (
                    self.apps.list_namespaced_deployment(
                        namespace
                    ).items
                )
            else:
                deployments = (
                    self.apps.list_deployment_for_all_namespaces().items
                )

            return [
                {
                    "name": deployment.metadata.name,
                    "namespace": deployment.metadata.namespace,
                    "replicas": deployment.spec.replicas,
                    "available_replicas": (
                        deployment.status.available_replicas
                        or 0
                    ),
                    "ready_replicas": (
                        deployment.status.ready_replicas
                        or 0
                    ),
                    "updated_replicas": (
                        deployment.status.updated_replicas
                        or 0
                    ),
                    "unavailable_replicas": (
                        deployment.status.unavailable_replicas
                        or 0
                    ),
                }
                for deployment in deployments
            ]