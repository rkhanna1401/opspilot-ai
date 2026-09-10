# OpsPilot AI

> AI-powered Operations Investigation Platform for Kubernetes and Cloud
> Engineers

OpsPilot AI is an AI-assisted operations platform designed to help
engineers investigate Kubernetes and cloud infrastructure problems using
Large Language Models (LLMs), Retrieval-Augmented Generation (RAG), and
workflow orchestration.

Unlike a general-purpose chatbot, OpsPilot is built around an
**investigation workflow**:

**Understand → Gather Evidence → Analyze → Identify Probable Root Cause
→ Recommend Actions**

The platform combines a conversational interface with structured
investigation workflows, Kubernetes diagnostics, RAG-based operational
knowledge, and AI-assisted investigation reporting.

------------------------------------------------------------------------

## Why OpsPilot?

Modern production systems generate large amounts of operational
information:

-   Kubernetes resources
-   Application and pod logs
-   Deployment information
-   Kubernetes events
-   Internal documentation
-   Runbooks
-   Previous incident knowledge

Finding a root cause often requires engineers to move between several
tools and manually correlate information.

OpsPilot brings this investigation workflow into a single conversational
interface.

The goal is not simply to ask an LLM:

> "What is wrong?"

Instead, OpsPilot aims to:

> **Collect evidence → understand context → investigate → correlate →
> explain → recommend**

------------------------------------------------------------------------

# What OpsPilot Does

## 1. Conversational Operations Assistant

OpsPilot understands the difference between normal conversation and
operational requests.

Examples of conversational messages:

``` text
hi
hello
good morning
thanks
sure, thanks
you're welcome
```

These are handled conversationally and do **not** trigger the
investigation workflow.

This prevents simple greetings and acknowledgements from producing
unnecessary investigation cards, RCA output, Kubernetes calls, or
retrieved context.

Operational requests are routed into the investigation workflow.

Examples:

``` text
Why is my pod crashing?
My deployment is stuck.
Why is nginx returning errors?
Why is my Kubernetes workload failing?
```

------------------------------------------------------------------------

## 2. Kubernetes Investigation

OpsPilot is designed to investigate Kubernetes operational problems such
as:

-   Deployment failures
-   Rollout problems
-   Pod failures
-   Pod details
-   Kubernetes events
-   Container/application symptoms
-   Node information
-   Namespace information
-   Cluster health signals

The investigation is evidence-oriented: operational information gathered
from Kubernetes is used as input to the analysis rather than treating an
LLM response as the evidence itself.

------------------------------------------------------------------------

## 3. Retrieval-Augmented Generation

OpsPilot includes a RAG foundation for retrieving relevant operational
knowledge.

Potential knowledge sources include:

-   Runbooks
-   Troubleshooting guides
-   Architecture documentation
-   Operational guides
-   Historical incident information
-   Internal engineering documentation

The RAG layer uses:

-   **LangChain**
-   **Qdrant**
-   Embeddings
-   Semantic retrieval

Conceptually:

``` text
Operational Documents
        │
        ▼
     Ingestion
        │
        ▼
    Embeddings
        │
        ▼
      Qdrant
        │
        │ Retrieval
        ▼
 Relevant Context
        │
        ▼
 Investigation Workflow
        │
        ▼
    AI Analysis
```

------------------------------------------------------------------------

## 4. AI-Assisted Root Cause Analysis

Investigation results are structured around the information an engineer
needs to understand an incident.

Typical output includes:

-   Investigation summary
-   Probable root cause
-   Supporting evidence/context
-   Recommended actions
-   Investigation status/severity

The intended reasoning flow is:

``` text
Symptom
   ↓
Evidence
   ↓
Analysis
   ↓
Probable Root Cause
   ↓
Recommended Action
```

------------------------------------------------------------------------

# Investigation Flow

A typical request follows this conceptual flow:

``` text
                    User Message
                         │
                         ▼
                Conversation Handling
                         │
                ┌────────┴────────┐
                │                 │
          Small Talk /       Operational
         Acknowledgement       Request
                │                 │
                ▼                 ▼
        Conversational       Investigation
           Response             Workflow
                                  │
                                  ▼
                         Context Retrieval
                                  │
                         ┌────────┴────────┐
                         ▼                 ▼
                     RAG Context      Operational Data
                         │                 │
                         └────────┬────────┘
                                  ▼
                            AI Analysis
                                  │
                                  ▼
                           Root Cause
                                  │
                                  ▼
                         Recommendations
                                  │
                                  ▼
                       Investigation Result
```

The conversational branch is important because a message such as
`thanks` should remain a conversation instead of accidentally triggering
a Kubernetes investigation.

------------------------------------------------------------------------

# Example Investigation

A user asks:

> Why is my nginx deployment failing?

OpsPilot can conceptually process the request through:

``` text
User Question
      ↓
Understand the Problem
      ↓
Gather Relevant Kubernetes Context
      ↓
Inspect Deployment
      ↓
Inspect Pods
      ↓
Inspect Events / Logs
      ↓
Correlate Evidence
      ↓
Determine Probable Root Cause
      ↓
Generate Recommendations
```

The frontend presents the resulting investigation as a structured report
instead of only returning an unstructured paragraph.

------------------------------------------------------------------------

# Current Web UI

OpsPilot currently provides a React + TypeScript conversational
interface.

The UI includes:

-   OpsPilot header and platform indicators
-   Conversation area
-   User and OpsPilot message bubbles
-   Kubernetes-focused chat input
-   Investigation result cards
-   Investigation status/severity indicators
-   Conversation sidebar
-   **New Investigation** action
-   Automatic scrolling through investigation output
-   Conversation/investigation state reset

### New Investigation

The **New Investigation** action starts a clean investigation session.

It resets the active frontend conversation/investigation state so a new
problem can be investigated without carrying the previous investigation
into the new session.

------------------------------------------------------------------------

# Architecture

The current architecture separates the conversational interface, API
layer, investigation workflow, operational tooling, retrieval, AI
analysis, and presentation.

``` text
                          User
                           │
                           ▼
                    React Web UI
                           │
                           ▼
                        FastAPI
                           │
                           ▼
                  Investigation API
                           │
                           ▼
                       LangGraph
                           │
             ┌─────────────┼─────────────┐
             │             │             │
             ▼             ▼             ▼
       Conversation       RAG       Operational
         Handling       /Qdrant        Tools
             │             │             │
             └─────────────┼─────────────┘
                           ▼
                      AI Analysis
                           │
                           ▼
                      Root Cause
                           │
                           ▼
                   Recommendations
                           │
                           ▼
                    Investigation
                        Result
                           │
                           ▼
                     React Web UI
```

The architecture is intentionally modular so individual components can
evolve without redesigning the entire application.

------------------------------------------------------------------------

# Core Engineering Principles

OpsPilot follows these principles:

-   Clean Architecture
-   Domain-oriented separation
-   Ports & Adapters
-   Dependency Injection
-   LangGraph workflow orchestration
-   Shared operational tools
-   Independently testable components
-   Separation of conversation handling from investigation
-   Evidence-driven investigation
-   Replaceable infrastructure adapters

The core design goal is:

> **Build production-oriented AI systems that are understandable,
> maintainable, testable, and extensible.**

------------------------------------------------------------------------

# Technology Stack

## AI / Orchestration

-   OpenAI
-   LangChain
-   LangGraph

## Retrieval

-   Qdrant
-   Retrieval-Augmented Generation (RAG)
-   Embeddings

## Backend

-   Python
-   FastAPI

## Frontend

-   React
-   TypeScript
-   Vite

## Platform

-   Kubernetes
-   Docker

------------------------------------------------------------------------

# Repository Structure

The project follows a layered structure.

``` text
opspilot-ai/
│
├── app/
│   ├── application/
│   ├── domain/
│   ├── infrastructure/
│   ├── graph/
│   ├── tools/
│   ├── presentations/
│   └── tests/
│
└── frontend/
    └── src/
        ├── api/
        ├── components/
        ├── hooks/
        ├── pages/
        ├── theme/
        └── types/
```

The exact internal structure may evolve as the platform is further
modularized.

------------------------------------------------------------------------

# Backend

The backend exposes the investigation workflow through FastAPI.

Primary investigation endpoint:

``` text
POST /api/v1/investigations
```

The backend is responsible for:

1.  Receiving an investigation request
2.  Handling conversational/non-investigation requests
3.  Running the investigation workflow when required
4.  Gathering operational context
5.  Performing AI-assisted analysis
6.  Returning the structured investigation result

------------------------------------------------------------------------

# Frontend

The frontend is implemented with React, TypeScript, and Vite.

Important UI modules include:

``` text
frontend/src/
│
├── api/
│   ├── client.ts
│   └── investigationApi.ts
│
├── components/
│   ├── ChatBubble.tsx
│   ├── ChatInput.tsx
│   ├── Header.tsx
│   ├── Sidebar.tsx
│   ├── InvestigationCard.tsx
│   ├── InvestigationTimeline.tsx
│   └── ...
│
├── hooks/
│   ├── useInvestigation.ts
│   ├── useConversation.ts
│   ├── useAutoScroll.ts
│   └── ...
│
├── pages/
│   └── ChatPage.tsx
│
├── types/
└── theme/
```

The frontend maintains the active conversation/investigation state and
renders structured investigation results.

------------------------------------------------------------------------

# Conversational Guardrails

A key part of the current platform is separating conversational messages
from investigation requests.

### Conversation

``` text
hi
hello
good morning
thanks
sure thanks
cool, thanks
you're welcome
```

### Investigation

``` text
Why is my pod crashing?
My deployment is stuck.
Why is nginx returning errors?
Why is my Kubernetes workload failing?
```

The objective is to avoid:

-   Unnecessary Kubernetes tool execution
-   Unnecessary RAG retrieval
-   Incorrect RCA generation
-   Investigation cards for simple acknowledgements
-   Treating conversational responses as operational incidents

This guardrail is part of the application workflow rather than relying
only on frontend behavior.

------------------------------------------------------------------------

# RAG Architecture

The RAG layer provides relevant operational knowledge to the
investigation workflow.

``` text
Operational Documents
        │
        ▼
     Ingestion
        │
        ▼
    Embeddings
        │
        ▼
      Qdrant
        │
        ▼
 Retrieval
        │
        ▼
Relevant Context
        │
        ▼
Investigation Workflow
        │
        ▼
AI Analysis
```

The architecture is intended to support organization-specific
operational knowledge instead of relying exclusively on the model's
general knowledge.

------------------------------------------------------------------------

# Running Locally

## Prerequisites

Install/configure:

-   Python
-   Node.js / npm
-   Docker Desktop
-   Kubernetes through Docker Desktop
-   Qdrant
-   Required LLM/API credentials

------------------------------------------------------------------------

## Start the Backend

Run the following commands from the **project root**:

``` powershell
cd C:\path\to\opspilot-ai

.\.venv\Scripts\Activate.ps1

uvicorn app.main:app --reload --port 8009
```

### Important

Run Uvicorn from the project root.

Do **not** run:

``` powershell
cd app
uvicorn main:app --reload --port 8009
```

The application imports modules using the `app.*` package path, so
starting Uvicorn from inside `app` can result in:

``` text
ModuleNotFoundError: No module named 'app'
```

The backend should be available at:

``` text
http://127.0.0.1:8009
```

------------------------------------------------------------------------

## Start the Frontend

From the frontend directory:

``` powershell
npm install
npm run dev
```

The Vite development server normally runs at:

``` text
http://localhost:5174
```

The exact port can vary based on the Vite configuration.

------------------------------------------------------------------------

# Development Status

## Completed

-   [x] FastAPI backend foundation
-   [x] React + TypeScript frontend
-   [x] LangChain integration
-   [x] LangGraph investigation workflow
-   [x] Qdrant-based RAG foundation
-   [x] Kubernetes investigation workflow
-   [x] AI-assisted investigation/RCA response
-   [x] Structured investigation UI
-   [x] Conversational/small-talk handling
-   [x] Acknowledgement handling
-   [x] Investigation state reset
-   [x] New Investigation flow
-   [x] Investigation result presentation
-   [x] Frontend/backend integration

## Current Hardening Areas

-   [ ] Broader automated test coverage
-   [ ] Production-grade observability
-   [ ] Persistent conversation/checkpoint storage
-   [ ] Additional Kubernetes diagnostic tools
-   [ ] Improved investigation planning/re-planning
-   [ ] Stronger evidence and citation presentation
-   [ ] Production deployment and security hardening
-   [ ] Additional cloud/platform integrations

------------------------------------------------------------------------

# Roadmap

## Near Term

-   Improve investigation accuracy
-   Expand Kubernetes diagnostics
-   Improve RAG ingestion and retrieval quality
-   Add stronger automated tests
-   Improve observability and debugging
-   Persist investigation history
-   Improve conversation continuity
-   Improve evidence presentation

## Future

``` text
                         User
                           │
                           ▼
                    Supervisor Agent
                           │
             ┌─────────────┴─────────────┐
             ▼                           ▼
      Cluster Health Agent        Incident Agent
             │                           │
             └─────────────┬─────────────┘
                           ▼
                 Shared Execution Engine
                           │
                           ▼
                      Tool Registry
                ┌──────────┼──────────┐
                ▼          ▼          ▼
           Kubernetes     Logs     Documents
                                      │
                                      ▼
                                     RAG
                                      │
                                      ▼
                                  RCA Engine
                                      │
                                      ▼
                              Investigation Report
                                      │
                           ┌──────────┼──────────┐
                           ▼          ▼          ▼
                         Web UI      REST       MCP
```

Potential future capabilities:

-   Supervisor/agent architecture
-   Specialist operational agents
-   Adaptive re-planning
-   Human-in-the-loop investigation
-   Parallel tool execution
-   MCP integration
-   Rich operational dashboards
-   GitHub integration
-   Cloud platform integrations
-   Notification workflows
-   Automated remediation
-   Self-healing workflows

------------------------------------------------------------------------

# Project Vision

OpsPilot is intended to evolve from an AI troubleshooting assistant into
an **AI Operations Investigation Platform**.

The long-term objective is not:

> "Ask an LLM what is wrong."

It is:

> **Collect evidence → understand context → investigate → correlate →
> explain → recommend → act**

This distinction is central to the platform's architecture.

------------------------------------------------------------------------

# Current Status

**OpsPilot AI --- Active Development**

The current implementation provides a working foundation consisting of:

-   Conversational web UI
-   FastAPI backend
-   LangGraph investigation workflow
-   Kubernetes-focused operational investigation
-   RAG foundation using Qdrant
-   AI-assisted investigation analysis
-   Structured investigation results
-   Conversation/small-talk guardrails
-   New Investigation/session reset flow

The project is being developed incrementally toward a broader AI-driven
operations platform./
