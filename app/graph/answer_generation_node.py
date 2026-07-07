from app.graph.state import RAGState
from app.core.ports.chat_model import BaseChatModel
from app.rag.prompt import RAG_PROMPT
from app.graph.base_node import BaseNode


class AnswerGenerationNode(BaseNode):

    def __init__(
        self,
        llm: BaseChatModel,
    ):
        self.llm = llm

    def __call__(
        self,
        state: RAGState,
    ) -> RAGState:

        context = "\n\n".join(
            document.page_content
            for document in state["documents"]
        )

# This does NOT call the LLM. When this called it simply becomes
# You are an expert assistant.

# Context:
# OOMKilled means...

# Question:
# Why did my pod crash?
# No OpenAI call.
        prompt = RAG_PROMPT.invoke(       
            {
                "context": context,
                "question": state["question"],
            }
        )
# This does call OpenAI.
        answer = self.llm.invoke(prompt)

        state["answer"] = answer

        return state