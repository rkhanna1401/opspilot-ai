from langchain_community.document_loaders import PyPDFLoader

class LangChainLoader:

    @staticmethod
    def load_pdf(path:str):
        loader = PyPDFLoader(path)
        return loader.load()
        