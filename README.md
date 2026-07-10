# OpsPilot AI

> Building an Enterprise-Grade Agentic AI Platform from First Principles

---

# Vision

OpsPilot AI is an enterprise AI platform for DevOps, Cloud, and Kubernetes engineers.

The objective is **not** to build another chatbot.

The objective is to build an AI platform capable of:

- Understanding enterprise documentation
- Searching incident history
- Reading logs
- Analyzing Kubernetes clusters
- Understanding YAML manifests
- Interacting with GitHub
- Deploying applications
- Planning multi-step workflows
- Collaborating using multiple AI agents

This repository intentionally follows **Clean Architecture**, **Ports & Adapters**, and **ADR-driven development**.

---

# Guiding Principles

Every feature is implemented using the following process:

1. Learn the underlying concept.
2. Build the raw SDK implementation.
3. Understand internal working.
4. Build the production implementation.
5. Introduce abstraction.
6. Apply Clean Architecture.
7. Write ADR.
8. Add tests.
9. Document the architecture.
10. Tag the milestone.

The goal is **understanding**, not merely making the code work.

---

# Project Roadmap

---

# Phase 1 — Project Foundation

## Objective

Build a production-ready project structure before introducing AI.

## Concepts

- Python project structure
- Virtual environments
- FastAPI
- Configuration management
- Dependency management
- Docker
- Clean Architecture
- Ports & Adapters

## Deliverables

- Project structure
- Configuration
- Docker Compose
- ADR process
- Unit test setup

---

# Phase 2 — Raw RAG (Learning)

## Objective

Understand how every RAG component works internally.

Nothing is hidden behind frameworks.

Everything is built using SDKs.

---

## Implemented

### Document Loader

- PDF parsing
- Metadata extraction

---

### Chunking

- Recursive splitting
- Chunk overlap
- Chunk size

---

### Embeddings

Using OpenAI SDK directly.

Learned:

- Tokens
- Embeddings
- Vector dimensions
- Batch embeddings

---

### Vector Database

Using Qdrant SDK directly.

Implemented:

- Collection creation
- Insert vectors
- Search vectors

---

### Retriever

Built custom retrieval.

---

### RAG Pipeline

Question

↓

Retriever

↓

Context

↓

Prompt

↓

LLM

↓

Answer

---

## Outcome

Complete understanding of:

- Embeddings
- Vector databases
- Similarity search
- Retrieval

---

This implementation has been archived for future reference.

---

# Phase 3 — Enterprise RAG

## Objective

Replace raw SDK implementations with enterprise libraries.

---

## Migration

Raw OpenAI

↓

LangChain OpenAI

---

Raw Qdrant SDK

↓

LangChain Qdrant

---

Raw Pipeline

↓

LangChain Components

---

## Introduced

### LangChain

- Document loaders
- Recursive text splitter
- OpenAI embeddings
- Qdrant vector store
- Retriever
- Prompt template

---

### Ports & Adapters

Business logic never depends on LangChain.

Everything depends on interfaces.

---

## Current Architecture

```
User

↓

Retriever

↓

Qdrant

↓

Context

↓

Prompt

↓

LLM

↓

Answer
```

---

## Outcome

Production-ready Enterprise RAG.

---

# Phase 4 — Agentic AI

## Objective

Transform RAG into an AI Agent.

---

## Concepts

- Tools
- Agents
- Planning
- State
- Graphs

---

## Learning Order

### 1. Tools

Python functions callable by LLM.

---

### 2. Tool Calling

LLM decides which tool to execute.

---

### 3. RAG Tool

Convert RAG into a reusable Tool.

---

### 4. LangGraph

Understand:

- Nodes
- Edges
- State
- Conditional routing

---

### 5. First Graph

START

↓

Tool

↓

END

---

### 6. Planner Agent

LLM decides:

- Which tool?
- In what order?
- Whether another tool is required?

---

### 7. Multi-Tool Agent

Examples:

- RAG
- Logs
- YAML
- JSON
- Incidents

---

# Phase 5 — Enterprise AI

## Objective

Introduce production features.

---

## Memory

Learn:

- Conversation Memory
- Summary Memory
- Persistent Memory
- Mem0
- Graph Memory

---

## Checkpointing

Resume execution after failures.

---

## Background Workers

Process large ingestion jobs asynchronously.

---

## Queues

Examples:

- RabbitMQ
- Azure Service Bus

---

## Observability

- Logging
- Metrics
- Tracing

---

# Phase 6 — Enterprise Tooling

## Objective

Build an AI platform for DevOps engineers.

---

## Planned Tools

- Kubernetes
- Docker
- Helm
- GitHub
- Azure
- AWS
- Terraform
- ArgoCD
- Prometheus
- Grafana

---

Example

User

↓

Deploy application

↓

Generate YAML

↓

Validate YAML

↓

Create PR

↓

Deploy

↓

Monitor

↓

Analyze logs

↓

Report

---

# Phase 7 — Multi-Agent Systems

Instead of one AI,

build specialized agents.

Examples

Deployment Agent

Responsible for:

- Build
- Deploy
- Verify
- Rollback

-------------------------

Cluster Health Agent

Responsible for:

- Node health
- Pod health
- Events
- Resources
- Alerts

-------------------------

Incident RCA Agent

Responsible for:

- Logs
- GitHub
- Kubernetes
- Prometheus
- Documentation

-------------------------

Interactive DevOps Copilot

Responsible for:

- Q&A
- Troubleshooting
- Guidance
---

# Final Vision

                        OpsPilot Platform

                               │

                     Planner / Orchestrator

                               │

     ┌───────────────┬──────────────┬──────────────┐

     ▼               ▼              ▼

 Deployment     Incident RCA    Cluster Health

     │               │              │

     └───────────────┼──────────────┘

                     ▼

              Shared Tool Registry

                     │

 ┌─────────┬────────┬─────────┬─────────┬──────────┐

 ▼         ▼        ▼         ▼         ▼

GitHub  Kubernetes Logs  Prometheus Documents

                     ▼

                 Shared Memory

                     ▼

                 Azure / AKS

                 
# Architecture Principles

Always follow:

```
Understand

↓

Design

↓

Implement

↓

Test

↓

Document

↓

ADR

↓

Refactor

↓

Version

↓

Release
```

Never skip directly to implementation.

---

# Repository Structure

```
app/

├── agents/
├── api/
├── core/
│   ├── ports/
│   ├── config.py
│   └── openai_client.py
│
├── ingestion/
│   ├── loaders/
│   ├── processors/
│   ├── pipeline.py
│   └── manager.py
│
├── langchain/
│   └── adapters/
│
├── memory/
├── models/
├── rag/
├── tools/
├── workflows/
```

---

# Version History

| Version | Description |
|----------|-------------|
| v0.1 | Raw SDK RAG |
| v0.2 | Enterprise LangChain RAG |
| v0.3 | Clean Architecture Refactoring |
| v0.4 | Agentic AI  |
| v0.5 | LangGraph |
| v0.6 | Multi-Tool Agent |
| v0.7 | Memory |
| v0.8 | Background Workers |
| v0.9 | DevOps Agent |
| v1.0 | Enterprise OpsPilot AI |

---

# Long-Term Goal

Become capable of designing and building production-grade AI systems—not by relying on frameworks alone, but by understanding the architecture, abstractions, and engineering decisions behind them.