from langchain_text_splitters import RecursiveCharacterTextSplitter
from app.domain.ports.splitter import BaseSplitter

class LangChainRecursiveTextSplitter(BaseSplitter):

    # Defines a splitter with chunk_size and overlap values
    def __init__(self, chunk_size:int = 1000, chunk_overlap:int=200):
        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size = chunk_size,
            chunk_overlap = chunk_overlap
        )

    # Pass the list of documents to split as per the defined splitter
    def split(self,documents):
        return self.splitter.split_documents(documents)