from app.graph.rag_state import RAGState
from app.domain.ports.base_retriever import BaseRetriever
from app.graph.base_node import BaseNode

class DocumentRetrievalNode(BaseNode):

    def __init__(self, retriever: BaseRetriever):
        self.retriever = retriever

    def __call__(self,state: RAGState) -> RAGState:
        douments = self.retriever.retrieve(
            state['question']
        )
        state['documents'] = douments

        return state
