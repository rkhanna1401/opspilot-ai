from langchain_openai import OpenAIEmbeddings
from app.core.config.settings import settings
from dotenv import load_dotenv
from app.domain.ports.embeddings import BaseEmbeddings

load_dotenv()

# Creates embeddings.
# Used during:

# ingestion
# query embedding
class LangChainOpenAIEmbeddings(BaseEmbeddings):

    def __init__(
            self
    ):
        self.embedding_model = OpenAIEmbeddings(
            model=settings.EMBEDDING_MODEL
        )

    
    def embed_documents(self,documents: list) -> list[list[float]]:
        text = [document.page_content for document in documents]

        return self.embedding_model.embed_documents(text)
    

    def embed_query(self, query: str) -> list[float]:
        return self.embedding_model.embed_query(query)
    

    @property
    def provider(self):
        return self.embedding_model