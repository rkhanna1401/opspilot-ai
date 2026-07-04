# ADR-005: Adopt Ports and Adapters Architecture

## Status

Accepted

## Context

OpsPilot AI is expected to support multiple AI frameworks
and providers including:

- LangChain
- LlamaIndex
- Azure OpenAI
- OpenAI
- Ollama

The application layer should remain independent of these
implementations.

## Decision

Introduce Ports (Protocols) in `core/ports`.

Each AI framework will provide adapters implementing those
ports.

Examples:

- BaseChatModel
- BaseRetriever
- BaseEmbeddings
- BaseVectorStore
- BaseLoader
- BaseSplitter

## Consequences

Benefits

- Framework independence
- Better testing
- Easier provider migration
- Better IntelliSense
- SOLID architecture

Trade-offs

- Slightly more boilerplate
- More interfaces to maintain