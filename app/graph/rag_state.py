from typing import TypedDict
from langchain_core.documents import Document


class RAGState(TypedDict):
    question: str
    tool: str
    context: str
    answer: str