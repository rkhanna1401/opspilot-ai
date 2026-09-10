from app.application.use_cases.investigate import InvestigateUseCase
from app.bootstrap.application import build_graph

graph = build_graph()


def get_investigate_use_case():
    return InvestigateUseCase(graph)