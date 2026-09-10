from app.graph.base_node import BaseNode
from app.graph.rag_state import RAGState
from app.presentations.formatters.root_cause_formatter import RootCauseFormatter


class AnswerGenerationNode(BaseNode):

    def __call__(
        self,
        state: RAGState,
    ) -> RAGState:

        return self.run(state)

    def run(
        self,
        state: RAGState,
    ) -> RAGState:

        state["report_summary"] = RootCauseFormatter.format(
            state["root_cause_analysis"],
        )

        return state