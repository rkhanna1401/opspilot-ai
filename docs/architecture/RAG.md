# Enterprise Retrieval-Augmented Generation (RAG)

## Overview

OpsPilot uses Retrieval-Augmented Generation (RAG) to incorporate enterprise
knowledge into operational investigations.

Rather than relying solely on the language model's built-in knowledge,
OpsPilot retrieves organization-specific information before generating
plans or reports.

This approach enables investigations to leverage runbooks, operational
documentation, previous incidents, and architecture guides.

---

# Motivation

Modern operational environments contain significant institutional knowledge
that is unavailable to public language models.

Examples include:

- Internal runbooks
- Deployment procedures
- Production architecture
- Incident retrospectives
- Operational playbooks
- Team documentation

Embedding this knowledge directly into prompts is neither scalable nor
maintainable.

RAG enables this knowledge to remain external while still being available
during investigations.

---

# Architecture

```
Enterprise Documents
        │
        ▼
Document Ingestion
        │
        ▼
Chunking
        │
        ▼
Embeddings
        │
        ▼
Vector Store
        │
        ▼
Retriever
        │
        ▼
Planner / Reporting
```

---

# Knowledge Sources

Examples include

- Markdown
- PDF
- Word documents
- YAML
- JSON
- Operational runbooks
- Architecture documentation
- Kubernetes manifests

Future sources

- Confluence
- SharePoint
- GitHub Wiki
- Jira
- ServiceNow

---

# Document Ingestion

Documents are normalized before indexing.

Typical pipeline

```
Load

↓

Clean

↓

Split

↓

Embed

↓

Store
```

---

# Retrieval

When a question requires enterprise knowledge

```
Question

↓

Embedding

↓

Similarity Search

↓

Relevant Documents

↓

Planner
```

The planner remains unaware of where the knowledge originated.

---

# Benefits

- Organization-specific responses
- Reduced hallucination
- Updatable knowledge
- Centralized knowledge management
- Reusable retrieval pipeline

---

# Future Enhancements

- Hybrid search
- Metadata filtering
- Semantic caching
- Multi-vector retrieval
- Knowledge graph integration
- Cross-repository search
- Personalized retrieval

---

# Design Principles

The RAG layer:

- retrieves knowledge
- never executes tools
- never performs planning
- never generates reports

Its responsibility is limited to knowledge retrieval.

---

# Relationship with the Planner

```
Question
      │
      ▼
Planner
      │
      ├──────────────┐
      ▼              │
Need Knowledge?      │
      │              │
      ▼              │
Retriever            │
      │              │
      ▼              │
Context              │
      └──────────────┘
             │
             ▼
Execution Plan
```

---

# Current Status

Implemented

- Enterprise RAG foundation
- Vector database integration
- SearchDocumentsTool
- LangChain integration

Planned

- Hybrid retrieval
- Cross-document ranking
- Multi-source retrieval
- AI-assisted evidence correlation