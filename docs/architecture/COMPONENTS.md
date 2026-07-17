# Components

This document describes the major architectural components of OpsPilot and
their responsibilities.

---

# 1. Planner

## Responsibility

Convert a natural language question into an executable investigation plan.

The planner determines **what** should be executed.

It never performs execution.

---

## Input

```text
Natural Language Question
```

Example

```text
Why is payment-api failing?
```

---

## Output

```text
ExecutionPlan
```

Containing one or more ordered PlanSteps.

Example

```text
Step 1
Kubernetes
Get Deployment

↓

Step 2
Kubernetes
Get Pods

↓

Step 3
Logs
Search Logs

↓

Step 4
Documents
Search Runbooks
```

---

## Responsibilities

- Understand user intent
- Break investigations into executable steps
- Select appropriate tools
- Produce typed requests
- Determine execution order

---

## Future

- Multi-agent planning
- Cost-aware planning
- Adaptive planning
- Re-planning
- Workflow optimization

---

# 2. Execution Engine

## Responsibility

Execute an ExecutionPlan.

The Execution Engine determines **how** the investigation is executed.

---

## Input

ExecutionPlan

---

## Output

ExecutionResult

---

## Responsibilities

- Execute every PlanStep
- Resolve tools
- Invoke tools
- Capture failures
- Continue execution
- Aggregate ToolResults

---

## Design Principles

The Execution Engine:

- does not know Kubernetes
- does not know GitHub
- does not know Documents

It only understands ToolType.

---

## Failure Strategy

Failures are captured.

Execution continues.

Example

```
Step 1 ✓

Step 2 ✗

Step 3 ✓

↓

ExecutionResult
```

OpsPilot always attempts to collect as much evidence as possible.

---

## Future

- Parallel execution
- Retry policies
- Timeouts
- Dependency resolution
- Human approvals

---

# 3. Tool Registry

## Responsibility

Resolve tool implementations.

The registry hides tool construction from the Execution Engine.

---

## Responsibilities

- Register tools
- Resolve tools
- Validate registrations

---

## Example

```
ToolType.KUBERNETES

↓

KubernetesTool
```

```
ToolType.DOCUMENTS

↓

DocumentsTool
```

The Execution Engine never instantiates tools directly.

---

## Future

- Dynamic plugins
- Versioned tools
- Remote tools
- Tenant-specific tools

---

# 4. Tools

Tools perform infrastructure operations.

Examples

- Kubernetes Tool
- Documents Tool
- GitHub Tool
- Logs Tool
- Notification Tool

---

## Responsibilities

- Execute one request
- Return ToolResult
- Hide infrastructure details

Tools never perform orchestration.

---

# 5. ToolResult

Represents the outcome of a single tool execution.

---

## Successful Result

```
ToolResult

success = true

context = <tool output>
```

---

## Failed Result

```
ToolResult

success = false

error = ...

traceback = ...
```

Failures become investigation evidence rather than application failures.

---

# 6. ExecutionResult

Represents the outcome of an investigation.

Contains

- ExecutionPlan
- ToolResults
- Overall success

ExecutionResult becomes the input to the Reporting Layer.

---

# 7. Investigation Report Generator

## Responsibility

Transform execution data into a human-readable investigation.

Owns all reporting business logic.

---

## Responsibilities

- Determine investigation status
- Summarize findings
- Collect evidence
- Generate recommendations

The generator never formats output.

---

## Example

```
ExecutionResult

↓

Critical

↓

Summary

↓

Evidence

↓

Recommendations
```

---

## Future

- Root cause analysis
- AI diagnosis
- Confidence score
- Severity classification
- Runbook recommendation

---

# 8. Investigation Formatter

Responsible only for presentation.

Supported outputs include

- Console
- Markdown
- HTML
- PDF
- Slack
- REST

Contains zero business logic.

---

# 9. RAG Layer

Provides enterprise knowledge during investigations.

Sources include

- Runbooks
- Internal documentation
- Architecture guides
- Previous incidents
- Operational playbooks

The retrieval mechanism is hidden behind ports.

---

# 10. Infrastructure Adapters

Infrastructure adapters integrate external systems.

Examples

- Kubernetes API
- OpenAI
- Qdrant
- LangChain
- GitHub
- PostgreSQL

Adapters implement domain ports.

Business logic never exists inside adapters.

---

# Complete Execution Pipeline

```
Question
      │
      ▼
Planner
      │
      ▼
ExecutionPlan
      │
      ▼
ExecutionEngine
      │
      ▼
ToolRegistry
      │
      ▼
Tools
      │
      ▼
ToolResult[]
      │
      ▼
ExecutionResult
      │
      ▼
InvestigationReportGenerator
      │
      ▼
InvestigationReport
      │
      ▼
Formatter
      │
      ▼
CLI / REST / Slack / UI
```

---

# Design Philosophy

The platform intentionally separates:

- Planning
- Execution
- Reporting
- Presentation
- Infrastructure

Each layer has a single responsibility and can evolve independently without
impacting the others.

This separation enables testability, extensibility, and long-term maintainability
as additional tools, workflows, and AI capabilities are introduced.