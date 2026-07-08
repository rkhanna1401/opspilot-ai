# ADR-008: Introduce Tool Registry and Tool-based Execution

## Status

Accepted

---

## Context

OpsPilot initially implemented a traditional Retrieval-Augmented Generation (RAG) pipeline.

Question
↓

Retriever

↓

LLM

↓

Answer

As the project evolved, the goal expanded from a document search system into an enterprise AI platform capable of interacting with multiple systems such as:

- Knowledge Base
- Kubernetes
- GitHub
- Azure
- Logs
- Prometheus

A fixed retrieval node could not easily support multiple capabilities.

---

## Decision

Introduce a Tool Registry and Tool execution layer.

The application now routes every question to an appropriate tool.

Question

↓

Router

↓

Tool Registry

↓

Selected Tool

↓

Context

↓

Answer Generation

---

## Architecture

Each capability is implemented as an independent Tool.

Examples:

- SearchDocumentsTool
- SearchLogsTool
- GitHubTool
- KubernetesTool

Every tool implements BaseTool.

The Tool Registry stores and retrieves tool implementations by name.

The Router is responsible only for selecting the correct tool.

The ToolNode is responsible only for executing the selected tool.

The AnswerGenerationNode remains responsible for reasoning over the returned context.

---

## Consequences

### Advantages

- Easily extensible
- Open/Closed Principle
- New tools require no graph changes
- Separation of concerns
- Supports enterprise agent architecture

### Tradeoffs

- Additional abstraction layer
- Registry maintenance
- Slightly higher initial complexity

---

## Removed Components

The following components became obsolete:

- RAGChain
- DocumentRetrievalNode
- Route Enum

Their responsibilities were replaced by ToolNode and ToolRegistry.

---

## Future Work

Planned tools include:

- GitHub Tool
- Kubernetes Tool
- Log Search Tool
- Prometheus Tool
- Azure Tool

The Tool Registry enables these integrations without modifying the workflow graph.