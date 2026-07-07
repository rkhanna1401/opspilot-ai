from langchain_core.prompts import ChatPromptTemplate


ROUTER_PROMPT = ChatPromptTemplate.from_messages(
 [
     (
         "system",
         """
        You are a routing assistant. Return only one of
        retrieve  
        end
        Use retrieve when the question requires searching any documents.
        Use end for casual conversation or greeting messages
        """
     ),
     (
         "human","{question}"
     )
 ]      
)