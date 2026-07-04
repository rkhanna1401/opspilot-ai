from langchain_community.document_loaders import PyPDFLoader
from app.core.ports.loader import BaseLoader

class LangChainPDFLoader(BaseLoader):

    @staticmethod
    def load_pdf(path:str):
        loader = PyPDFLoader(path)
        return loader.load()
        