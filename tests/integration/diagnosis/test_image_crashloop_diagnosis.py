from app.application.diagnosis.analyzers.crash_loop_analyzer import CrashLoopAnalyzer
from app.application.diagnosis.analyzers.image_pull_analyzer import (
    ImagePullAnalyzer,
)
from app.application.diagnosis.diagnosis_engine import DiagnosisEngine
from app.application.execution.execution_engine import ExecutionEngine
from app.application.planner.llm_planner import LLMPlanner

from app.application.rag.retriever import Retriever
from app.domain.ports import vectorstore
from app.infrastructure.adapters.kubernetes_client import KubernetesClient
from app.infrastructure.adapters.openai_chat_model import (
    LangChainOpenAIChatModel,
)

from app.infrastructure.adapters.openai_embeddings import LangChainOpenAIEmbeddings
from app.infrastructure.adapters.qdrant_vectorstore import LangChainQdrantVectorStore
from app.tools.kubernetes_tool import KubernetesTool

from app.tools.logs_tool import LogsTool
from app.tools.search_documents_tool import SearchDocumentsTool
from app.tools.tool_registry import ToolRegistry


def main():
    """
    Execute an end-to-end deployment investigation and diagnose the
    underlying Kubernetes failure.
    """

    #
    # Planner
    #
    planner = LLMPlanner(
        LangChainOpenAIChatModel(),
    )
    vectorstore = LangChainQdrantVectorStore(
        embedding_model=LangChainOpenAIEmbeddings(),
    )
    retriever = Retriever(
        vector_store=vectorstore,
    )

    question = "Why is crash-loop-demo failing?"

    print("=" * 80)
    print("QUESTION")
    print("=" * 80)
    print(question)

    #
    # Execution Plan
    #
    plan = planner.create_plan(question)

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
    SearchDocumentsTool(retriever)
)

    #
    # Execute Investigation
    #
    engine = ExecutionEngine(registry)

    execution = engine.execute(plan)

    print("\n" + "=" * 80)
    print("EXECUTION RESULT")
    print("=" * 80)
    print(execution)

    #
    # Diagnosis
    #
    diagnosis_engine = DiagnosisEngine(
        analyzers=[
            ImagePullAnalyzer(),
            CrashLoopAnalyzer()
        ]
    )

    diagnosis = diagnosis_engine.diagnose(
        execution
    )

    print(diagnosis)


if __name__ == "__main__":
    main()