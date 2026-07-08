from app.graph.rag_state import RAGState
from archive.v1_rag_graph_sdk.graph.route import Route
from app.core.ports.chat_model import BaseChatModel
from app.rag.router_prompt import ROUTER_PROMPT

# Responsibility: Chooses which tool should answer the question.
#
# Example:
# Hi
# ↓

# end

# OOMKilled?

# ↓

# search_documents

class RouterNode:

    def __init__(self, llm:BaseChatModel):
        self.llm = llm

    def __call__(self, state: RAGState) -> RAGState:

        prompt = ROUTER_PROMPT.invoke(
            {"question": state["question"]}
        )

        response = self.llm.invoke(prompt)
        print(f"Router selected: [{response}]")
        state["tool"] = response.strip().lower()

        return state
    
    def route_question(self, state: RAGState) -> str:

       if state["tool"] == "search_documents":
            return "tool"

       return "end"