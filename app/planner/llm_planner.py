from app.core.ports.base_planner import BasePlanner
from app.core.ports.base_chat_model import BaseChatModel
from langchain_core.messages import HumanMessage, SystemMessage
from app.planner.planner_prompt import PLANNER_SYSTEM_PROMPT
import json

from app.domain.exception.planner_exception import PlannerException
from app.domain.models.execution_plan import ExecutionPlan
from app.domain.models.plan_step import PlanStep


class LLMPlanner(BasePlanner):

    def __init__(self, chat_model: BaseChatModel):
        self._chat_model = chat_model


    def _create_messages(self, user_query: str) -> list:
        """
        Create the messages sent to the LLM.

        Responsibility
        --------------
        Builds the conversation context required by the planner LLM.

        Args
        ----
        user_query : str
            The user's natural language request.

        Returns
        -------
        list
            List of LangChain message objects.
        """
        return [
            SystemMessage(content=PLANNER_SYSTEM_PROMPT),
            HumanMessage(content=user_query),
        ]



    def _call_llm(self, messages: list) -> str:
        """
        Invoke the configured chat model.

        Responsibility
        --------------
        Sends planner messages to the LLM and returns its raw response.

        Args
        ----
        messages : list
            Conversation messages.

        Returns
        -------
        str
            Raw LLM response.
        """
        response = self._chat_model.invoke(messages)

        return response
    

    def _parse_plan(self, response: str) -> ExecutionPlan:
        """
        Parse the LLM response into an ExecutionPlan.

        Responsibility
        --------------
        Converts the JSON returned by the LLM into domain models.

        Args
        ----
        response : str
            Raw JSON response from the planner LLM.

        Returns
        -------
        ExecutionPlan
            Parsed execution plan.

        Raises
        ------
        PlannerException
            If the response cannot be parsed.
        """
        try:
            data = json.loads(response)

            steps = [
                PlanStep(
                    id=step["id"],
                    tool=step["tool"],
                    action=step["action"],
                    input=step.get("input", {}),
                    reason=step.get("reason", ""),
                    depends_on=step.get("depends_on", []),
                )
                for step in data.get("steps", [])
            ]

            return ExecutionPlan(
                goal=data["goal"],
                confidence=data.get("confidence", 1.0),
                steps=steps,
            )

        except Exception as ex:
            raise PlannerException(
                f"Failed to parse execution plan: {ex}"
            ) from ex
    

    def create_plan(self, user_query: str) -> ExecutionPlan:
        """
        Generate an execution plan for the given user query.
        """
        messages = self._create_messages(user_query)
        response = self._call_llm(messages)
        return self._parse_plan(response)