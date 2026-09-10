
from app.application.rca.rca_generator import RCAGenerator
from app.graph.base_node import BaseNode
from app.graph.rag_state import RAGState
from langchain_core.messages import AIMessage


class RCANode(BaseNode):

    def __init__(
        self,
        generator: RCAGenerator,
    ):
        self._generator = generator

    def run(
        self,
        state: RAGState,
    ) -> RAGState:

        state["root_cause_analysis"] = (
            self._generator.generate(
                question=state["question"],
                plan=state["execution_plan"],
                result=state["execution_result"],
            )
        )

        state.setdefault("messages", []).append(
            AIMessage(
                content=state["root_cause_analysis"].summary
            )
        )

        return state