from langgraph.graph import StateGraph, START, END
from app.graph.answer_generation_node import AnswerGenerationNode
from app.graph.rag_state import RAGState
from app.core.ports.chat_model import BaseChatModel
from app.core.ports.base_retriever import BaseRetriever
from app.graph.router_node import RouterNode
from app.graph.tool_node import ToolNode
from app.tools.tool_registry import ToolRegistry
from app.tools.search_documents_tool import SearchDocumentsTool

# Responsibility: Builds and executes the LangGraph workflow.
class RAGGraph:

    def __init__(
        self,
        llm: BaseChatModel,
        retriever: BaseRetriever,
    ):

        # Nodes
        self.answer_node = AnswerGenerationNode(llm)
        self.router_node = RouterNode(llm)

        # Registry
        registry = ToolRegistry()
        registry.register(
            SearchDocumentsTool(retriever)
        )

        # Tool Node
        self.tool_node = ToolNode(registry)

        # Graph
        builder = StateGraph(RAGState)

        builder.add_node("router", self.router_node)
        builder.add_node("tool", self.tool_node)
        builder.add_node("generate", self.answer_node)

        builder.add_edge(START, "router")

        builder.add_conditional_edges(
            "router",
            self.router_node.route_question,
            {
                "tool": "tool",
                "end": END,
            },
        )

        builder.add_edge("tool", "generate")
        builder.add_edge("generate", END)

        self.workflow = builder.compile()

    def invoke(self, question: str) -> str:

        initial_state: RAGState = {
            "question": question,
            "tool": "",
            "context": "",
            "answer": "",
        }

        result = self.workflow.invoke(initial_state)

        return result["answer"]