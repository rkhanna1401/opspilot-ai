from dataclasses import dataclass

from app.domain.enums.cluster_health_action import (
    ClusterHealthAction,
)


@dataclass(slots=True, frozen=True)
class ClusterHealthRequest:

    action: ClusterHealthAction

    namespace: str | None = None

    include_events: bool = False