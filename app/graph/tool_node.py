from app.graph.rag_state import RAGState
from app.core.ports.base_tool import BaseTool
from app.tools.tool_registry import ToolRegistry

# Responsibility: Executes the tool selected by the router.
# It never knows which tool.
class ToolNode:

    def __init__(self, registry: ToolRegistry):
        self.registry = registry

    def __call__(self, state: RAGState):

        tool = self.registry.get(
            state["tool"]
        )
        print(f"Executing tool: {state['tool']}")

        state["context"] = tool.execute(
            state["question"]
        )
        return state