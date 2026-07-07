from app.graph.state import RAGState
from app.graph.route import Route
from app.core.ports.chat_model import BaseChatModel
from app.graph.router_prompt import ROUTER_PROMPT

class RouterNode:

    def __init__(self, llm:BaseChatModel):
        self.llm = llm

    def __call__(self, state: RAGState) -> RAGState:
        return state
    

    def route_question(self,state: RAGState) -> Route:

        prompt = ROUTER_PROMPT.invoke(
            {
            "question": state["question"]
            }
        )
        response = self.llm.invoke(prompt)
        return Route(response.content.strip().lower())