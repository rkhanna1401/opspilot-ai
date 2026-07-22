from dataclasses import dataclass, field


@dataclass(slots=True)
class ExecutionContext:
    """
    Responsibility
    --------------
    Stores runtime information discovered during plan execution.

    Why
    ---
    The planner produces an abstract plan. As steps execute,
    the Execution Engine enriches this context with discovered
    runtime values such as pod names, deployment names and services.

    Future
    ------
    May store:
    - Deployment
    - Pod
    - ReplicaSet
    - Service
    - Namespace
    - Node
    - PVC
    - Ingress
    """

    deployment: str | None = None

    pod: str | None = None

    namespace: str | None = None

    service: str | None = None