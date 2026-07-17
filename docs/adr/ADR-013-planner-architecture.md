# ADR-013: Planner Architecture

## Status

Accepted

---

## Context

LLMs should not execute infrastructure operations directly.

Their responsibility is to reason about user intent and produce an execution
strategy.

Execution must remain deterministic.

---

## Decision

Introduce a Planner responsible for converting user questions into an
ExecutionPlan.

The planner produces typed requests.

Execution is delegated to the Execution Engine.

---

## Responsibilities

Planner

- Interpret user intent
- Select tools
- Produce ordered plan
- Generate typed requests

The planner never:

- executes tools
- formats output
- generates reports

---

## Resulting Architecture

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

---

## Benefits

- Deterministic execution
- LLM isolation
- Easier testing
- Replaceable planning strategies

---

## Future Evolution

- Multi-agent planners
- Cost-aware planning
- Adaptive planning
- Plan optimization
- Re-planning

---

## References

ADR-003 Domain Driven Pipeline

ADR-008 Graph Foundation