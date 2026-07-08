from langchain_core.tools import tool
from app.tools.search_documents_tool import SearchDocumentsTool

class LangChainSearchDocumentsTool:
    def __init__(self,searchTool:SearchDocumentsTool):
        self.search_tool = searchTool


    def get_tool(self):

        @tool
        def search_documents(question:str):
            """
            Search documents to answer the user question
            """
            return self.search_tool.execute(question)
        
        return search_documents