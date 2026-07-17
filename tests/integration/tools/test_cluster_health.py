from app.application.execution.execution_engine import ExecutionEngine
from app.application.planner.llm_planner import LLMPlanner
from app.application.reporting.investigation_report_generator import InvestigationReportGenerator
from app.infrastructure.adapters.kubernetes_client import KubernetesClient
from app.infrastructure.adapters.openai_chat_model import LangChainOpenAIChatModel
from app.presentations.formatters.investigation_formatter import InvestigationFormatter
from app.tools.kubernetes_tool import KubernetesTool
from app.tools.tool_registry import ToolRegistry


def main():

    planner = LLMPlanner(
        LangChainOpenAIChatModel(),
    )

    question = (
        "Is my Kubernetes cluster healthy?"
    )

    plan = planner.create_plan(
        question
    )

    plan = planner.create_plan(question)

    registry = ToolRegistry()

    registry.register(
        KubernetesTool(
            KubernetesClient()
        )
    )

    engine = ExecutionEngine(registry)

    execution = engine.execute(plan)

    generator = InvestigationReportGenerator()

    report = generator.generate(
        title="Cluster Health Investigation",
        execution_result=execution,
    )

    print(
        InvestigationFormatter.format(report)
    )


if __name__ == "__main__":
    main()