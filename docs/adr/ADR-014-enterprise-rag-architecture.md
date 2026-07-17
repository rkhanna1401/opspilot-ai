# ADR-014: Enterprise RAG Architecture

## Status

Accepted

---

## Context

Operational investigations require knowledge that does not reside within the
language model.

Examples include:

- Runbooks
- Internal documentation
- Architecture guides
- Deployment notes
- Previous incidents

This knowledge should be retrieved dynamically rather than embedded in prompts.

---

## Decision

Adopt Retrieval-Augmented Generation (RAG) as the enterprise knowledge layer.

The RAG subsystem retrieves relevant organizational knowledge before the LLM
produces an answer.

The planner and reporting components consume retrieved context without knowing
how retrieval is implemented.

---

## Resulting Architecture

Knowledge Sources
        │
        ▼
Document Ingestion
        │
        ▼
Vector Store
        │
        ▼
Retriever
        │
        ▼
Planner / Reporting

---

## Benefits

- Organization-specific answers
- Reduced hallucination
- Updatable knowledge
- Reusable retrieval pipeline

---

## Future Evolution

- Hybrid search
- Knowledge graphs
- Multi-vector retrieval
- Semantic caching
- Personalized retrieval
- Cross-repository search

---

## References

ADR-005 LangChain Adoption

ADR-007 Ports and Adapters