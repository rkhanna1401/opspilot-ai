# OpsPilot - Project State

**Version:** v0.5
**Status:** Active Development

---

# Vision

Build an enterprise-grade AI DevOps Platform capable of:

- Interactive DevOps Assistant
- Deployment Verification
- Incident Investigation
- Cluster Health Monitoring
- Autonomous Root Cause Analysis
- Deployment Automation
- Future Self-Healing Workflows

---

# Architecture

                    OpsPilot Platform

                           │

                    Planner (LLM)

                           │

                  Execution Engine

                           │

        ┌──────────────────┼──────────────────┐

        ▼                  ▼                  ▼

 Interactive        Deployment        Cluster Health

 Workflow            Workflow            Workflow

        │                  │                  │

        └──────────────────┼──────────────────┘

                           ▼

                     Shared Tool Registry

                           │

GitHub

Kubernetes

Logs

Documents

Azure

Notifications

---

# Engineering Principles

- Clean Architecture
- Ports & Adapters
- Dependency Injection
- LangGraph Workflows
- User Story Driven Development
- One Planner
- One Execution Engine
- Shared Tools
- Shared Memory
- Real integrations before new features
- Every sprint must end with working software

---

# Completed User Stories

## ✅ US-001 Enterprise RAG Assistant

Status: Completed

Capabilities

- LangGraph
- Qdrant
- OpenAI
- SearchDocumentsTool
- SearchLogsTool
- Answer Generation
- Planner integration

---

## ✅ US-002 Deployment Verification

Status: Completed

Capabilities

- Deployment Workflow
- Kubernetes Adapter
- Kubernetes Tool
- Docker Desktop Kubernetes
- Deployment Status
- Rollout Status
- Pods
- Nodes
- Events
- Namespaces

---

# Current Platform

## Planner

Current

MockPlanner

Reason

Architecture validation.

Future

LLM Planner.

---

## Execution Engine

Current

Graph executes first planned tool.

Future

Execute multi-step plans.

---

## Kubernetes

Status

Production Ready (Docker Desktop)

Supported

- Deployments
- Rollouts
- Pods
- Pod Details
- Events
- Nodes
- Namespaces

---

## GitHub

Status

Not Started

---

## Notifications

Status

Not Started

---

## Azure

Status

Not Started

---

# Current Sprint

Sprint 10

Goal

Replace MockPlanner with an LLM Planner and introduce a reusable Execution Engine capable of executing multi-step plans.

---

# Product Backlog

| ID | Story | Status |
|----|-------|--------|
| US-001 | Enterprise RAG Assistant | ✅ |
| US-002 | Deployment Verification | ✅ |
| US-003 | Automated Deployment Investigation | 🔄 |
| US-004 | Cluster Health Monitoring | ⏳ |
| US-005 | Autonomous Incident Response | ⏳ |
| US-006 | GitHub Deployment Workflow | ⏳ |
| US-007 | Azure Deployment Workflow | ⏳ |
| US-008 | Cluster Remediation Workflow | ⏳ |

---

# ADRs

- ADR-001 Clean Architecture
- ADR-002 Ports & Adapters
- ADR-003 LangGraph
- ADR-004 Tool Registry
- ADR-005 Planner Integration
- ADR-006 Kubernetes Integration

---

# Coding Standards

Every class must contain

- Responsibility
- Why this class exists
- Future implementation
- Method documentation
- Architecture notes (when required)

---

# Definition of Done

A feature is complete only when:

- Architecture reviewed
- Unit tests passing
- Integration tested
- Documentation updated
- ADR updated (if architecture changed)
- Git tag created (major milestones)

---

# Next Sprint

Build the final Planner architecture.

Deliverables

- LLM Planner
- Plan model
- Execution Engine
- Multi-tool execution
- Remove MockPlanner permanently


<!-- Current Sprint

Sprint 10

Status

Completed ✅ -->
# Sprint closure - task accomplished

User
 │
 ▼
Planner
 │
 ▼
Execution Engine
 │
 ▼
Tool Registry
 │
 ├── Kubernetes
 ├── Logs
 └── Documents
 │
 ▼
Answer Generation


## PROJECT_STATE
Completed
•	US-001 Enterprise RAG
•	US-002 Deployment Verification
•	US-003 Deployment Investigation
•	US-004.1 Cluster Health Collection
•	Investigation Reporting Engine

Architecture
Planner -> ExecutionPlan -> ExecutionEngine -> ToolRegistry -> Tools -> ToolResult[] -> ExecutionResult -> InvestigationReportGenerator -> InvestigationReport -> Formatter
Next
•	US-004.2 Intelligent Cluster Health Diagnosis
•	Documents Tool
•	Logs Tool
•	GitHub Tool
•	Notification Tool
•	REST API
•	Web UI
