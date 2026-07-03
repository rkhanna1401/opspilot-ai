# ADR-003: Adopt LangChain as the Infrastructure Layer

## Status

Accepted

---

## Context

The project initially implemented every RAG component manually:

- Custom PDF Loader
- Custom Chunker
- OpenAI SDK Wrapper
- Qdrant SDK Wrapper

The objective was to understand the internals of Retrieval-Augmented Generation (RAG).

Once the concepts were understood, maintaining custom implementations would introduce unnecessary maintenance overhead.

---

## Decision

Adopt LangChain as the infrastructure implementation while preserving the existing architecture.

The following components will be replaced:

| Raw Implementation | LangChain |
|--------------------|-----------|
| PdfLoader | PyPDFLoader |
| TextChunker | RecursiveCharacterTextSplitter |
| OpenAIEmbedder | OpenAIEmbeddings |
| Qdrant SDK | QdrantVectorStore |

Business logic, application flow, and project structure remain unchanged.

---

## Consequences

### Advantages

- Less boilerplate code
- Mature implementations
- Better ecosystem support
- Easy integration with LangGraph

### Disadvantages

- Dependency on LangChain APIs
- Reduced visibility into internal implementation

---

## Architecture

Application

↓

LangChain Adapter

↓

LangChain Library

↓

OpenAI / Qdrant