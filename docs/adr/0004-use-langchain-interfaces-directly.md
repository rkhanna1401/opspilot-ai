# 0004: Use LangChain's interfaces directly

**Context.** The first version wrapped the chat model, embeddings, vector store, retriever and tools in its own ports
and adapters: about 100 files, most of which passed a call on to the next one.

**Decision.** `BaseChatModel`, `Embeddings`, `VectorStore` and `BaseTool` from LangChain are already those interfaces.
The code depends on them, and one function in `api.py` creates the real ones.

**Consequences.** Tests pass in fakes through the same interfaces, and another model provider is a one-line change.
Replacing LangChain itself would mean changing the agent, which is accepted for a project of this size.
