# ADR-006: Constructor-Based Dependency Injection

## Status

Accepted

---

## Context

As more infrastructure components were introduced
(OpenAI, Qdrant, LangChain),
creating dependencies inside classes would tightly couple the implementation.

Example:

class VectorStore:

    def __init__(self):
        self.embedder = OpenAIEmbeddings()

This prevents replacement of implementations and makes testing difficult.

---

## Decision

Dependencies will always be injected through constructors.

Example

embedder = LangChainEmbeddings()

vector_store = LangChainVectorStore(
    embedding_model=embedder.provider
)

---

## Consequences

### Advantages

- Loose coupling
- Easier unit testing
- SOLID (Dependency Inversion Principle)
- Easy migration to Azure OpenAI, Ollama or other providers

### Disadvantages

- Slightly more wiring during application startup

---

## Future

All application dependencies will eventually be assembled from a single composition root.

app/bootstrap/container.py