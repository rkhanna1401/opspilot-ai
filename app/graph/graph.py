from langgraph.graph import StateGraph, START, END
from app.application.execution.execution_engine import ExecutionEngine
from app.application.rca.rca_generator import RCAGenerator
from app.domain.enums.investigation_status import InvestigationStatus
from app.domain.models.investigation_report import InvestigationReport
from app.graph.execution_node import ExecutionNode
from app.graph.rag_state import RAGState
from app.domain.ports.base_chat_model import BaseChatModel
from app.domain.ports.base_retriever import BaseRetriever
from app.graph.rca_node import RCANode
from app.application.planner.llm_planner import LLMPlanner
from app.graph.planner_node import PlannerNode
from app.infrastructure.adapters.kubernetes_client import KubernetesClient
from app.tools.kubernetes_tool import KubernetesTool
from app.tools.logs_tool import LogsTool
from app.tools.tool_registry import ToolRegistry
from app.tools.search_documents_tool import SearchDocumentsTool
from langgraph.checkpoint.memory import MemorySaver

# Responsibility: Builds and executes the LangGraph workflow.
class RAGGraph:

    def __init__(
        self,
        llm: BaseChatModel,
        retriever: BaseRetriever,
    ):
        planner = LLMPlanner(llm)
        rca_generator = RCAGenerator(llm)
        # Nodes
     
        self.planner_node = PlannerNode(planner)
        self.rca_node = RCANode(rca_generator)
        kubernetes_client = KubernetesClient()
        # Registry
        registry = ToolRegistry()
        registry.register(
            SearchDocumentsTool(retriever)
        )
        # registry.register(
        #     SearchLogsTool(kubernetes_client)
        # )
        registry.register(
         KubernetesTool(kubernetes_client)
        )
        registry.register(
            LogsTool(kubernetes_client)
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
        builder.add_node("rca", self.rca_node)

        builder.add_edge(START, "planner")

        builder.add_edge("planner", "execution_node")

        builder.add_edge("execution_node", "rca")

        builder.add_edge("rca", END)
        memory = MemorySaver()

        self.workflow = builder.compile(
            checkpointer=memory
        )

        #self.workflow = builder.compile()

    def invoke(
    self,
    question: str,
    thread_id: str,
) -> InvestigationReport:
        initial_state: RAGState = {
        "question": question,
        "messages": [],
        "planner_trace": [],
        "execution_plan": None,
        "execution_result": None,
        "root_cause_analysis": None,
        }

        config = {
            "configurable": {
                "thread_id": thread_id,
            }
        }

        result = self.workflow.invoke(
            initial_state,
            config=config,
        )

        return InvestigationReport(
            title="OpsPilot Investigation",
            status=InvestigationStatus.CRITICAL,
            summary=result["root_cause_analysis"].summary,
            root_cause_analysis=result["root_cause_analysis"],
            execution_result=result["execution_result"],
        )