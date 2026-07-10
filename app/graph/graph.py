from langgraph.graph import StateGraph, START, END
from app.execution.execution_engine import ExecutionEngine
from app.graph.answer_generation_node import AnswerGenerationNode
from app.graph.execution_node import ExecutionNode
from app.graph.rag_state import RAGState
from app.core.ports.base_chat_model import BaseChatModel
from app.core.ports.base_retriever import BaseRetriever
from app.langchain.adapters.kubernetes_client import KubernetesClient
from app.planner.llm_planner import LLMPlanner
from app.planner.planner_node import PlannerNode
from app.tools.kubernetes_tool import KubernetesTool
from app.tools.tool_registry import ToolRegistry
from app.tools.search_documents_tool import SearchDocumentsTool
from app.tools.search_logs_tool import SearchLogsTool

# Responsibility: Builds and executes the LangGraph workflow.
class RAGGraph:

    def __init__(
        self,
        llm: BaseChatModel,
        retriever: BaseRetriever,
    ):
        planner = LLMPlanner()
        # Nodes
        self.answer_node = AnswerGenerationNode(llm)
        self.planner_node = PlannerNode(planner)
        kubernetes_client = KubernetesClient()
        # Registry
        registry = ToolRegistry()
        registry.register(
            SearchDocumentsTool(retriever)
        )
        registry.register(
            SearchLogsTool()
        )
        registry.register(
         KubernetesTool(kubernetes_client)
        )
        # Tool Node
       # self.tool_node = ToolNode(registry)

        # Execution Node
        execution_engine = ExecutionEngine(registry)
        self.execution_node = ExecutionNode(execution_engine)

        # Graph
        builder = StateGraph(RAGState)

        builder.add_node("planner", self.planner_node)
        builder.add_node("execution_node", self.execution_node)
        builder.add_node("generate", self.answer_node)

        builder.add_edge(START, "planner")

        builder.add_edge("planner", "execution_node")

        builder.add_edge("execution_node", "generate")

        builder.add_edge("generate", END)

        self.workflow = builder.compile()

    def invoke(self, question: str) -> str:

        initial_state: RAGState = {
            "question": question,
            "answer": "",
            "execution_plan": None,
            "execution_result": None,
        }

        result = self.workflow.invoke(initial_state)

        return result["answer"]