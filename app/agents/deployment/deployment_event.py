from dataclasses import dataclass


@dataclass
class DeploymentEvent:
    """
    Represents a deployment request received by the Deployment Agent.

    Responsibility:
        Encapsulates deployment information coming from an external
        system such as GitHub Actions, Azure DevOps or ArgoCD.

    Future:
        This class will eventually be created automatically from
        GitHub Webhooks or Azure DevOps Pipeline events.
    """

    repository: str
    branch: str
    commit: str