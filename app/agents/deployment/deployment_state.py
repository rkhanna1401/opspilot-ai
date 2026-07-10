from typing import TypedDict


class DeploymentState(TypedDict):
    """
    Shared state passed between all Deployment Agent nodes.

    Responsibility:
        Acts as the single source of truth during the deployment
        verification workflow.

    Why does this exist?
        LangGraph passes one mutable state object between nodes.
        Every node reads from and writes to this state.

    Future:
        Additional fields such as deployment id, namespace,
        pod name, notification status and investigation results
        will be added as the agent evolves.
    """

    repository: str
    branch: str
    commit: str

    deployment_status: str

    failure_reason: str

    summary: str