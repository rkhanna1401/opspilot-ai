# ADR-001: Initial Technology Stack

## Status
Accepted

## Context

We are building an enterprise AI platform that will evolve from a RAG application into a multi-agent system.

The platform should be:

- Modular
- Docker-friendly
- Kubernetes deployable
- Cloud agnostic
- Production ready

## Decision

Use the following technologies:

| Component | Technology |
|-----------|------------|
| Language | Python |
| API | FastAPI |
| Container | Docker |
| Vector Database | Qdrant |
| Metadata Database | PostgreSQL |
| LLM | OpenAI (initially) |
| Agent Framework | LangGraph (later) |

## Consequences

Pros

- Large AI ecosystem
- Easy local development
- Easy Kubernetes deployment
- Extensible architecture

Cons

- Dependent on OpenAI API initially
- Additional migration required if switching to local models