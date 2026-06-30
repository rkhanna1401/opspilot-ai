# ADR-004: Use Abstractions Before Vendor Implementations

## Status

Accepted

## Context

The project should not depend directly on OpenAI.

Future providers may include:

- Ollama
- Azure OpenAI
- Voyage AI

## Decision

Introduce BaseEmbedder.

Concrete implementations inherit from BaseEmbedder.

## Consequences

Pros

- Easy provider replacement
- Better testing
- Dependency inversion

## Current Architecture

                    User Uploads File
                            │
                            ▼
                     LoaderManager
                            │
        ┌───────────────────┼──────────────────┐
        ▼                   ▼                  ▼
   PdfLoader          LogLoader         YamlLoader
                            │
                            ▼
                        Document
                            │
                            ▼
                     TextChunker
                            │
                            ▼
                   List[Chunk]
                            │
                            ▼
                    BaseEmbedder
                            ▲
                            │
                  OpenAIEmbedder
                            │
                            ▼
              List[ChunkEmbedding]

## Class Relationship

                  BaseLoader
                      ▲
       ┌──────────────┼──────────────┐
       ▼              ▼              ▼
 PdfLoader      LogLoader      JsonLoader

-------------------------------------------------------------------------------

                 BaseEmbedder
                      ▲
                      │
              OpenAIEmbedder

-------------------------------------------------------------------------------

Document

↓

TextChunker

↓

Chunk

↓

OpenAIEmbedder

↓

ChunkEmbedding

## Current Data flow:

pod.log

↓

LogLoader

↓

Document

↓

Chunker

↓

Chunk1

Chunk2

Chunk3

↓

OpenAIEmbedder

↓

ChunkEmbedding1

ChunkEmbedding2

ChunkEmbedding3

