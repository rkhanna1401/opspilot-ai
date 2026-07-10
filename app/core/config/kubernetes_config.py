from dataclasses import dataclass


@dataclass
class KubernetesConfig:
    """
    Configuration required by Kubernetes tools.
r
    """

    kubeconfig: str

    namespace: str