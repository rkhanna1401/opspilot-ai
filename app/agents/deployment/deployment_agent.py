from app.agents.deployment.deployment_event import DeploymentEvent
from app.agents.deployment.deployment_graph import DeploymentGraph


class DeploymentAgent:
    """
    Entry point of the Deployment Verification Agent.

    Responsibility:
        Receives deployment events and delegates execution
        to the Deployment Graph.

    Why does this class exist?
        Clients should never interact with LangGraph directly.
        They only communicate with an Agent.

    Future:
        This agent may be triggered by:
            - GitHub Webhooks
            - Azure DevOps Pipelines
            - GitHub Actions
            - ArgoCD Notifications
    """

    def __init__(self, graph: DeploymentGraph):
        """
        Inject the Deployment Graph.

        Dependency Injection keeps the Agent independent of the
        workflow implementation.
        """
        self.graph = graph

    def run(self, event: DeploymentEvent):
        """
        Execute the Deployment Agent.

        Input:
            DeploymentEvent

        Output:
            Final DeploymentState
        """

        return self.graph.invoke(event)