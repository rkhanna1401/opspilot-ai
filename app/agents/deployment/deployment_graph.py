"""
Deployment Verification Workflow

                    START
                      │
                      ▼
          Verify Deployment
                      │
          ┌───────────┴───────────┐
          ▼                       ▼
     Notify Success      Investigate Failure
          │                       │
          └───────────┬───────────┘
                      ▼
                  Finish
                      │
                     END

Responsibility:
    Orchestrates the Deployment Verification Agent.

Architecture:
    Graph -> Nodes -> Tools -> External Systems
"""

from langgraph.graph import StateGraph, START, END

from app.agents.deployment.deployment_state import DeploymentState
from app.agents.deployment.deployment_event import DeploymentEvent
from app.agents.deployment.routing import DeploymentRouter

from app.agents.deployment.nodes.verify_deployment_node import VerifyDeploymentNode
from app.agents.deployment.nodes.investigate_failure_node import InvestigateFailureNode
from app.agents.deployment.nodes.notify_node import NotifyNode
from app.agents.deployment.nodes.finish_node import FinishNode

from app.langchain.adapters.kubernetes_client import KubernetesClient
from app.tools.kubernetes_tool import KubernetesTool

class DeploymentGraph:
    """
    Builds and executes the Deployment Agent workflow.

    Responsibility:
        Configure LangGraph nodes, edges and routing.

    Why does this exist?

        Agent
            ↓
        Graph
            ↓
        Nodes
            ↓
        Tools

    """

    def __init__(self):
        kubernetes = KubernetesClient()
        kubernetes_tool = KubernetesTool(kubernetes)
        
        self.verify_node = VerifyDeploymentNode(kubernetes_tool)
        self.investigate_node = InvestigateFailureNode()
        self.notify_node = NotifyNode()
        self.finish_node = FinishNode()

        self.router = DeploymentRouter()

        builder = StateGraph(DeploymentState)

        builder.add_node("verify", self.verify_node)
        builder.add_node("investigate", self.investigate_node)
        builder.add_node("notify", self.notify_node)
        builder.add_node("finish", self.finish_node)

        builder.add_edge(START, "verify")

        builder.add_conditional_edges(
            "verify",
            self.router.route,
            {
                "notify": "notify",
                "investigate": "investigate",
            },
        )

        builder.add_edge("notify", "finish")
        builder.add_edge("investigate", "finish")
        builder.add_edge("finish", END)

        self.workflow = builder.compile()

    def invoke(
        self,
        event: DeploymentEvent,
    ):

        initial_state: DeploymentState = {
            "repository": event.repository,
            "branch": event.branch,
            "commit": event.commit,
            "deployment_status": "",
            "failure_reason": "",
            "summary": "",
        }

        return self.workflow.invoke(initial_state)