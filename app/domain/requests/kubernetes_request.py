from dataclasses import dataclass

from app.domain.enums.kubernetes_action import KubernetesAction
from app.domain.requests.base_request import BaseRequest


@dataclass(frozen=True, slots=True)
class KubernetesRequest(BaseRequest):
    """
    Responsibility
    --------------
    Represents a Kubernetes operation requested by the Execution Engine.

    Why
    ---
    Provides a strongly-typed contract between the Execution Engine and
    KubernetesTool.

    Future
    ------
    May be extended with:
    - label_selector
    - field_selector
    - since_seconds
    - follow
    """

    action: KubernetesAction

    namespace: str

    deployment: str | None = None

    pod: str | None = None

    container: str | None = None

    tail_lines: int = 200