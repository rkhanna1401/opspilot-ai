import json

from langchain_core.messages import HumanMessage, SystemMessage

from app.domain.models.execution_plan import ExecutionPlan
from app.domain.models.execution_result import ExecutionResult
from app.domain.models.root_cause_analysis import RootCauseAnalysis
from app.domain.ports.base_chat_model import BaseChatModel
from app.presentations.formatters.plan_formatter import PlanFormatter
from app.presentations.formatters.result_formatter import ResultFormatter

from .rca_prompt import RCA_SYSTEM_PROMPT


class RCAGenerator:
    """
    Responsibility
    --------------
    Generates Root Cause Analysis from collected evidence.
    """

    def __init__(
        self,
        chat_model: BaseChatModel,
    ):
        self._chat_model = chat_model

    def generate(
        self,
        question: str,
        plan: ExecutionPlan,
        result: ExecutionResult,
    ) -> RootCauseAnalysis:

        messages = self._create_messages(
            question,
            plan,
            result,
        )
        response = self._call_llm(messages)

        print("\n" + "=" * 80)
        print("RCA LLM RESPONSE")
        print("=" * 80)
        print(response)
        print("=" * 80 + "\n")

       
        return self._parse_response(
            response,
        )

    def _create_messages(
        self,
        question: str,
        plan: ExecutionPlan,
        result: ExecutionResult,
    ):
        plan = PlanFormatter.format(plan)

        result = ResultFormatter.format(result)

        return [
            SystemMessage(
                content=RCA_SYSTEM_PROMPT,
            ),
            HumanMessage(
                content=f"""
Question:
{question}

Execution Plan:
{plan}

Execution Result:
{result}

Return ONLY valid JSON.
"""
            ),
        ]

    def _call_llm(
        self,
        messages,
    ) -> str:

        response = self._chat_model.invoke(
            messages,
        )

        if isinstance(
            response,
            str,
        ):
            return response

        return response.content

    def _parse_response(
    self,
    response: str,
) -> RootCauseAnalysis:

        response = response.strip()

        if response.startswith("```"):
            response = response.replace("```json", "")
            response = response.replace("```", "")
            response = response.strip()

        data = json.loads(response)

        summary = (
            data.get("summary")
            or data.get("why")
            or "No summary generated."
        )

        probable_root_cause = (
            data.get("probable_root_cause")
            or data.get("most_probable_root_cause")
            or "Unknown"
        )

        if data.get("recommendations"):
             recommendations = data["recommendations"]

        elif "next_troubleshooting_step" in data:
            recommendations = [
                data["next_troubleshooting_step"]
            ]

        else:
            recommendations = []

        return RootCauseAnalysis(
            summary=summary,
            probable_root_cause=probable_root_cause,
            supporting_evidence=data.get(
                "supporting_evidence",
                [],
            ),
            recommendations=recommendations,
            confidence=data.get(
                "confidence",
                0.0,
            ),
        )