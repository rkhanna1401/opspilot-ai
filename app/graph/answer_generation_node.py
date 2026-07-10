from app.graph.rag_state import RAGState
from app.core.ports.base_chat_model import BaseChatModel
from app.rag.prompt import RAG_PROMPT
from app.graph.base_node import BaseNode


# Responsibility: Uses the retrieved context and asks the LLM to produce the final answer.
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

        execution_result = state["execution_result"]

        context = "\n\n".join(
            str(step.output.context)
            for step in execution_result.step_results
            if step.success and step.output is not None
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