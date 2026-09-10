from app.domain.models.investigation_report import InvestigationReport
from app.graph.graph import RAGGraph


class InvestigateUseCase:

    def __init__(self, graph: RAGGraph):
        self.graph = graph

    def execute(
    self,
    question: str,
    thread_id: str,
) -> InvestigationReport:

        return self.graph.invoke(
            question=question,
            thread_id=thread_id,
        )