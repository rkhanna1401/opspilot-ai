from abc import ABC, abstractmethod


class BaseKubernetes(ABC):
    """
    Port for Kubernetes operations.

    Responsibility:
        Defines all Kubernetes operations available to OpsPilot.

    Why does this exist?

        Business logic must never depend directly on the
        Kubernetes Python SDK.

        Every Agent communicates with Kubernetes through
        this Port.

    Future:
        This interface will continue to grow as new agents
        require additional Kubernetes capabilities.
    """

    @abstractmethod
    def get_deployment_status(
        self,
        deployment: str,
        namespace: str,
    ) -> str:
        """Return deployment status."""
        pass

    @abstractmethod
    def get_pods(
        self,
        namespace: str,
    ):
        """Return all pods in a namespace."""
        pass

    @abstractmethod
    def describe_pod(
        self,
        pod_name: str,
        namespace: str,
    ):
        """Return detailed pod information."""
        pass

    @abstractmethod
    def get_events(
        self,
        namespace: str,
    ):
        """Return namespace events."""
        pass

    @abstractmethod
    def get_nodes(self):
        """Return cluster nodes."""
        pass

    @abstractmethod
    def rollout_status(
        self,
        deployment: str,
        namespace: str,
    ):
        """Return rollout status."""
        pass

    @abstractmethod
    def get_namespaces(self):
        """Return all namespaces."""
        pass

    @abstractmethod
    def get_pod_logs(
        self,
        pod_name: str,
        namespace: str,
        tail_lines: int = 200,
    ) -> str:
        """
        Return recent logs for a pod.
        """

    @abstractmethod
    def get_pods_by_deployment(
        self,
        deployment: str,
        namespace: str,
    ) -> list[str]:
        """
        Return pod names belonging to a deployment.
        """