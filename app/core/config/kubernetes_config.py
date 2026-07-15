from dataclasses import dataclass


@dataclass
class KubernetesConfig:
    """
    Configuration required by Kubernetes tools.

    """

    kubeconfig: str

    namespace: str