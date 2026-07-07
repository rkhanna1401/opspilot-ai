from langgraph.graph import StateGraph,START, END
from app.graph.answer_generation_node import AnswerGenerationNode
from app.graph.document_retrieval_node import DocumentRetrievalNode
from app.graph.state import RAGState
from app.core.ports.chat_model import BaseChatModel
from app.core.ports.retriever import BaseRetriever
from app.graph.router_node import RouterNode
from app.graph.route import Route

class RAGGraph:
    def __init__(self, llm: BaseChatModel, retriever: BaseRetriever):
        self.answer_node = AnswerGenerationNode(llm)
        self.retrieve_node = DocumentRetrievalNode(retriever)
        self.router_node = RouterNode(llm)
        builder = StateGraph(RAGState)
        builder.add_node("retrieve",self.retrieve_node)
        builder.add_node("generate",self.answer_node)
        builder.add_node("router", self.router_node)
        builder.add_edge(START,"router")
       # router =  Current node, route_question =  Function that decides routing, {Routing Table -> retrieve node or to end node}
        builder.add_conditional_edges("router",self.router_node.route_question,{
            Route.RETRIEVE_NODE:"retrieve",
            Route.END_NODE:END
        })
        builder.add_edge("retrieve","generate")
        builder.add_edge("generate",END)
        self.workflow = builder.compile()

    def invoke(self, question: str) -> str:
        initial_state: RAGState  = {
            "question": question,
            "documents":[],
            "answer":""
        }

        result = self.workflow.invoke(initial_state)
        return result["answer"]
        
