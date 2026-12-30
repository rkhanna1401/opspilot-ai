"""What the model is allowed to do: read one namespace and search the runbooks. Nothing here can write."""

from langchain_core.tools import BaseTool, tool
from langchain_core.vectorstores import VectorStore

from opspilot.cluster import Cluster


def make_tools(cluster: Cluster, runbooks: VectorStore) -> list[BaseTool]:
    @tool
    def list_deployments() -> str:
        """List every deployment with its ready replicas. Use it when the question names no deployment."""
        return cluster.list_deployments()

    @tool
    def describe_deployment(name: str) -> str:
        """Show a deployment's image, limits, pods, container states, restarts and last exit reason."""
        return cluster.describe_deployment(name)

    @tool
    def get_events(name: str) -> str:
        """Show recent Kubernetes events for a deployment: image pulls, scheduling, probes, back-offs."""
        return cluster.get_events(name)

    @tool
    def get_logs(name: str) -> str:
        """Show the last log lines of a deployment's least healthy pod, from before its last restart."""
        return cluster.get_logs(name)

    @tool(response_format="content_and_artifact")
    def search_runbooks(query: str) -> tuple[str, list[str]]:
        """Search the team's runbooks. Describe the failure, e.g. 'container exits with OOMKilled'."""
        found = runbooks.similarity_search(query, k=3)
        text = "\n\n".join(f"[{d.metadata['source']}] {d.page_content}" for d in found)
        return text or "No runbook matches.", [d.metadata["source"] for d in found]

    return [list_deployments, describe_deployment, get_events, get_logs, search_runbooks]
