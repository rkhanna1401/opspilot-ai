# ADR-012: Tool Registry

## Status

Accepted

---

## Context

OpsPilot interacts with multiple external systems.

Examples include:

- Kubernetes
- Documents
- GitHub
- Logs
- Notifications

The Execution Engine should not know how these tools are constructed or
located.

---

## Decision

Introduce a Tool Registry responsible for resolving tool implementations.

Tools register themselves using their ToolType.

The Execution Engine requests tools from the registry instead of constructing
them directly.

---

## Responsibilities

Tool Registry

- Register tools
- Resolve tools
- Validate registrations

Execution Engine

- Consume registry
- Never instantiate tools

---

## Benefits

- Loose coupling
- Dependency inversion
- Easy testing
- Runtime extensibility

---

## Future Evolution

- Plugin loading
- Dynamic discovery
- Versioned tools
- Remote tools
- Multi-tenant registries

---

## References

ADR-004 Abstraction First

ADR-007 Ports and Adapters