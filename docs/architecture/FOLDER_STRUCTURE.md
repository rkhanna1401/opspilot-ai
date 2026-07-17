# Project Structure

## Overview

OpsPilot follows Clean Architecture.

The project is organized by responsibility rather than technology.

```
app/
```

contains the production application.

```
tests/
```

contains unit and integration tests.

---

# app/

```
app/
├── application/
├── domain/
├── graph/
├── infrastructure/
├── presentations/
├── tools/
```

---

# application/

Contains application use cases.

Responsibilities

- Planning
- Execution
- Reporting
- RAG workflows

Business orchestration lives here.

---

## planner/

Creates execution plans.

Responsible for

- LLM interaction
- Prompting
- Plan generation

---

## execution/

Contains

- Execution Engine

Coordinates tool execution.

---

## reporting/

Contains

- InvestigationReportGenerator

Transforms execution data into reports.

---

# domain/

Contains business models.

Examples

- ExecutionPlan
- ToolResult
- InvestigationReport
- Requests
- Enums
- Ports

The domain never depends on infrastructure.

---

## models/

Business entities.

---

## requests/

Strongly typed requests.

Examples

- KubernetesRequest
- DocumentRequest
- LogRequest
- NotificationRequest

---

## ports/

Interfaces implemented by infrastructure.

Examples

- ChatModel
- Retriever
- KubernetesClient

---

## enums/

Shared enumerations.

Examples

- ToolType
- KubernetesAction
- InvestigationStatus

---

# graph/

Contains LangGraph workflow implementation.

Responsible for coordinating application nodes.

Future workflows will reuse this package.

---

# infrastructure/

Contains adapter implementations.

Examples

- Kubernetes API
- OpenAI
- LangChain
- Qdrant
- PostgreSQL

Infrastructure implements domain ports.

---

# tools/

Contains executable tools.

Examples

- KubernetesTool
- DocumentsTool
- GitHubTool
- NotificationTool

Each tool performs one responsibility.

---

# presentations/

Presentation layer.

Responsible for formatting output.

Examples

- Console formatter
- Markdown formatter
- HTML formatter
- Slack formatter

Contains no business logic.

---

# tests/

Contains

```
tests/

├── unit/

├── integration/
```

Unit tests verify individual components.

Integration tests verify complete workflows.

---

# Dependency Direction

```
Presentation

↓

Application

↓

Domain

↑

Infrastructure
```

Only infrastructure depends on external systems.

---

# Design Philosophy

The project structure intentionally separates

- Business rules
- Orchestration
- Infrastructure
- Presentation

Each package has a single responsibility.

This enables

- Maintainability
- Testability
- Extensibility
- Independent evolution

as the platform grows.