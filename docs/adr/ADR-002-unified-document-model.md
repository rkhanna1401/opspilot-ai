# ADR-002: Unified Document Ingestion

## Status

Accepted

## Context

The platform will ingest multiple data sources including:

- PDF
- Markdown
- YAML
- JSON
- Log files
- journalctl output

The downstream RAG pipeline should not care about the original source format.

## Decision

All loaders must produce a common Document object.

The ingestion pipeline will operate on this common representation.

## Consequences

Pros

- Easy to add new loaders
- Cleaner architecture
- Common processing pipeline

Cons

- Every loader must implement the common interface