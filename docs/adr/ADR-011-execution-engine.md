# ADR-011: Execution Engine

## Status

Accepted

---

## Context

The planner determines *what* work should be performed, but it should not
execute infrastructure operations directly.

OpsPilot requires a dedicated component responsible for coordinating the
execution of an ExecutionPlan while remaining independent of the underlying
tools.

The execution mechanism must also tolerate partial failures so that an
investigation can complete even when individual steps fail.

---

## Decision

Introduce a dedicated Execution Engine responsible for executing an
ExecutionPlan.

The Execution Engine shall:

- iterate over plan steps
- resolve tools through the Tool Registry
- execute each request
- capture execution failures
- continue execution after failures
- return a single ExecutionResult

The engine contains orchestration logic only.

It must not contain infrastructure-specific business logic.

---

## Responsibilities

Execution Engine

- Execute plan steps
- Resolve tools
- Handle execution failures
- Aggregate ToolResults
- Produce ExecutionResult

The engine is not responsible for:

- planning
- reporting
- formatting
- diagnosis
- tool implementation

---

## Resulting Architecture

Planner
        │
        ▼
ExecutionPlan
        │
        ▼
ExecutionEngine
        │
        ▼
ToolResult[]
        │
        ▼
ExecutionResult

---

## Consequences

### Positive

- Clear separation between planning and execution
- Supports future parallel execution
- Supports retry policies
- Supports dependency resolution
- Enables resilient investigations

### Negative

- Introduces an orchestration layer
- Requires standardized tool contracts

---

## Future Evolution

- Parallel execution
- Retry policies
- Timeouts
- Human approval
- Workflow branching
- Re-planning

---

## References

ADR-003 Domain Driven Pipeline

ADR-007 Ports and Adapters