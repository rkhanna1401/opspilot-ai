from app.core.config.settings import settings
from langchain_openai import ChatOpenAI
from app.domain.ports.base_chat_model import BaseChatModel


# Adapter over OpenAI Chat API.
class LangChainOpenAIChatModel(BaseChatModel):

    def __init__(self,
                 model:str=settings.CHAT_MODEL, temperature:float=0):
        self.llm = ChatOpenAI(
            model=model,
            temperature=temperature
        )

    @property
    def provider(self):
        return self.llm
    

    def invoke(self, prompt) -> str:
        response = self.llm.invoke(prompt)
        return response.content