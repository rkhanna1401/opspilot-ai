# ADR-003: Domain-Driven AI Pipeline

## Status

Accepted

## Context

The platform processes heterogeneous data sources such as PDFs, logs, YAML, JSON and Markdown.

Each processing stage should have a single responsibility and operate on strongly typed domain models.

## Decision

The ingestion pipeline is divided into independent stages.

Document
→ Chunk
→ ChunkEmbedding
→ Vector Store

Each stage owns exactly one responsibility.

## Consequences

Pros

- Testable
- Replaceable
- Easy to extend
- Supports multiple embedding providers
- Supports future queues and distributed workers

Cons

- More classes
- Slightly more boilerplate