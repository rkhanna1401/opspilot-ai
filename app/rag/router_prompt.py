from langchain_core.prompts import ChatPromptTemplate


ROUTER_PROMPT = ChatPromptTemplate.from_messages(
[
    (
        "system",
        """
You are a routing assistant.

Return EXACTLY one of these values:

search_documents
end

Rules:
- Return search_documents for any technical question that requires searching the knowledge base.
- Return end for greetings or casual conversation.

Return ONLY the word.
"""
    ),
    ("human", "{question}")
]
)