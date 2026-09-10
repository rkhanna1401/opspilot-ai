from app.domain.enums.cluster_health_action import ClusterHealthAction
from app.domain.enums.document_action import DocumentAction
from app.domain.enums.kubernetes_action import KubernetesAction
from app.domain.enums.log_action import LogAction
from app.domain.enums.tool_type import ToolType
from app.domain.ports.base_planner import BasePlanner
from app.domain.ports.base_chat_model import BaseChatModel
from langchain_core.messages import BaseMessage, HumanMessage, SystemMessage
from app.application.planner.planner_prompt import PLANNER_SYSTEM_PROMPT
import json

from app.domain.exceptions.planner_exception import PlannerException
from app.domain.models.execution_plan import ExecutionPlan
from app.domain.models.plan_step import PlanStep
from app.domain.requests.cluster_health_request import ClusterHealthRequest
from app.domain.requests.document_request import DocumentRequest
from app.domain.requests.kubernetes_request import KubernetesRequest
from app.domain.requests.tool_request import ToolRequest
from app.domain.requests.log_request import LogRequest


class LLMPlanner(BasePlanner):

    def __init__(self, chat_model: BaseChatModel):
        self._chat_model = chat_model


    def _create_messages(
    self,
    user_query: str,
    history: list[BaseMessage] | None = None,
) -> list[BaseMessage]:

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
        messages: list[BaseMessage] = [
            SystemMessage(content=PLANNER_SYSTEM_PROMPT),
        ]

        if history:
            messages.extend(history)

        messages.append(
            HumanMessage(content=user_query)
        )

        return messages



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
        """
        try:
            data = json.loads(response)

            steps: list[PlanStep] = []

            for raw_step in data.get("steps", []):

                try:
                    tool = ToolType(raw_step["tool"])
                except ValueError as ex:
                    raise PlannerException(
                        f"Unknown tool '{raw_step['tool']}' returned by planner."
                    ) from ex

                step_input = raw_step.get("input", {})

                payload = self._build_request(
                    tool,
                    step_input,
                    raw_step,
                )

                request = ToolRequest(
                    tool=tool,
                    action=payload.action,
                    payload=payload,
                )

                steps.append(
                    PlanStep(
                        id=raw_step["id"],
                        request=request,
                        reason=raw_step.get(
                            "reason",
                            "",
                        ),
                        depends_on=raw_step.get(
                            "depends_on",
                            [],
                        ),
                    )
                )
            goal = data.get("goal")

            if not goal:
                raise PlannerException(
                    "Planner response is missing 'goal'."
                )

            return ExecutionPlan(
                goal=goal,
                confidence=data.get("confidence", 1.0),
                steps=steps,
            )

        except Exception as ex:
            raise PlannerException(
                f"Failed to parse execution plan: {ex}"
            ) from ex
        

    def create_plan(
    self,
    user_query: str,
    history: list[BaseMessage] | None = None,
) -> ExecutionPlan:
        """
        Generate an execution plan for the given user query.
        """
        messages = self._create_messages(
            user_query,
            history,
        )

        response = self._call_llm(messages)

        return self._parse_plan(response)
    
    def _build_request(self, tool: ToolType, step_input: dict, raw_step: dict,) -> (
    KubernetesRequest
    | ClusterHealthRequest
    | LogRequest
    | DocumentRequest
):
        """
        Build the strongly-typed request object for a tool.
        """

        if tool == ToolType.KUBERNETES:

            raw_action = raw_step["action"]

            #
            # Cluster Health
            #
            if raw_action in {
                action.value
                for action in ClusterHealthAction
            }:

                return ClusterHealthRequest(
                    action=ClusterHealthAction(raw_action),
                    namespace=step_input.get("namespace"),
                )

            #
            # Deployment Investigation
            #
            action = KubernetesAction(raw_action)

            return KubernetesRequest(
                action=action,
                namespace=step_input.get(
                    "namespace",
                    "default",
                ),
                deployment=step_input.get("name"),
                pod=step_input.get("pod"),
            )
        elif tool == ToolType.LOGS:

            action = LogAction(raw_step["action"])

            return LogRequest(
                action=action,
                namespace=step_input.get(
                    "namespace",
                    "default",
                ),
                pod=step_input.get("pod"),
                container=step_input.get("container"),
                tail_lines=step_input.get(
                    "tail_lines",
                    200,
                ),
                search_pattern=step_input.get("search_pattern"),
            )

        elif tool == ToolType.DOCUMENTS:

            action = DocumentAction(raw_step["action"])

            return DocumentRequest(
                action=action,
                query=step_input.get(
                    "query",
                    "",
                ),
            )

        raise PlannerException(
            f"Unsupported tool: {tool.value}"
        )