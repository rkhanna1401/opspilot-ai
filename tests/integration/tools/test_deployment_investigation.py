from app.application.execution.execution_engine import ExecutionEngine
from app.application.planner.llm_planner import LLMPlanner
from app.application.reporting.investigation_report_generator import (
    InvestigationReportGenerator,
)
from app.infrastructure.adapters.kubernetes_client import KubernetesClient
from app.infrastructure.adapters.openai_chat_model import LangChainOpenAIChatModel
from app.infrastructure.adapters.openai_embeddings import LangChainOpenAIEmbeddings
from app.infrastructure.adapters.qdrant_vectorstore import (
    LangChainQdrantVectorStore,
)
from app.presentations.formatters.investigation_formatter import (
    InvestigationFormatter,
)
from app.tools.kubernetes_tool import KubernetesTool
from app.tools.logs_tool import LogsTool
from app.tools.search_documents_tool import SearchDocumentsTool
from app.tools.tool_registry import ToolRegistry


def main():

    planner = LLMPlanner(
        LangChainOpenAIChatModel(),
    )

    question = (
        "Why is broken-nginx failing?"
    )

    print("=" * 80)
    print("QUESTION")
    print("=" * 80)
    print(question)

    #
    # Planner
    #
    plan = planner.create_plan(question)

    print("\n" + "=" * 80)
    print("EXECUTION PLAN")
    print("=" * 80)
    print(plan)

    #
    # Registry
    #
    kubernetes = KubernetesClient()

    registry = ToolRegistry()

    registry.register(
        KubernetesTool(kubernetes)
    )

    registry.register(
        LogsTool(kubernetes)
    )

    registry.register(
        SearchDocumentsTool(
            LangChainQdrantVectorStore(LangChainOpenAIEmbeddings())
        )
    )

    #
    # Execution
    #
    engine = ExecutionEngine(registry)

    execution = engine.execute(plan)

    print("\n" + "=" * 80)
    print("EXECUTION RESULT")
    print("=" * 80)
    print(execution)

    #
    # Report
    #
    generator = InvestigationReportGenerator()

    report = generator.generate(
        title="Deployment Investigation",
        execution_result=execution,
    )

    print("\n" + "=" * 80)
    print("FINAL REPORT")
    print("=" * 80)

    print(
        InvestigationFormatter.format(report)
    )


if __name__ == "__main__":
    main()