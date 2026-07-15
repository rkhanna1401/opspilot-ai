from app.application.planner.llm_planner import LLMPlanner
from app.langchain.adapters.openai_chat_model import LangChainOpenAIChatModel

planner = LLMPlanner(LangChainOpenAIChatModel())

plan = planner.create_plan(
    "Why is payment-api deployment failing?"
)

print(plan)