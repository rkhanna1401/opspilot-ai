from dotenv import load_dotenv
from app.core.config import CHAT_MODEL
from langchain_openai import ChatOpenAI
from app.core.ports.chat_model import BaseChatModel
from langchain_core.messages import BaseMessage


load_dotenv()

class LangChainOpenAIChatModel(BaseChatModel):

    def __init__(self,
                 model:str=CHAT_MODEL, temperature:float=0):
        self.llm = ChatOpenAI(
            model=model,
            temperature=temperature
        )

    @property
    def provider(self):
        return self.llm
    

    def invoke(self, prompt):
        response = self.llm.invoke(prompt)
        return response