from app.domain.ports.base_kubernetes import BaseKubernetes


class ClusterHealthCollector:
    """
    Collect cluster health information.

    Responsibility
    --------------
    Provides a simple abstraction for retrieving the current
    health state of Kubernetes resources.

    Why
    ---
    Keeps Kubernetes-specific retrieval logic out of the
    execution engine and planner.

    Future
    ------
    Additional health checks such as node conditions,
    resource utilization, and cluster-wide diagnostics
    can be added here.
    """

    def __init__(
        self,
        kubernetes: BaseKubernetes,
    ):
        self.kubernetes = kubernetes

    def collect_nodes(self):
        return self.kubernetes.get_nodes()

    def collect_pods(self, namespace=None):
        return self.kubernetes.get_pods(namespace)

    def collect_deployments(self, namespace=None):
        return self.kubernetes.get_deployments(namespace)

    def collect_namespaces(self):
        return self.kubernetes.get_namespaces()