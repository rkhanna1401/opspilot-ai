# ADR-010: Investigation Reporting Layer

## Status

Accepted

---

## Context

OpsPilot executes investigation plans by invoking one or more tools such as
Kubernetes, Documents, Logs and GitHub.

Initially, the execution pipeline terminated immediately whenever a tool
encountered an exception. This prevented partial investigations from being
reported and exposed raw implementation errors directly to the user.

As the platform evolved, execution became resilient and capable of continuing
despite individual tool failures. This introduced a new requirement:

> How should execution results be transformed into a user-friendly
> investigation report?

This concern should remain independent from both planning and execution.

---

## Decision

Introduce a dedicated **Reporting Layer** responsible for converting execution
results into an investigation report.

The reporting layer consists of two components:

- InvestigationReportGenerator
- InvestigationFormatter

Responsibilities are divided as follows:

### InvestigationReportGenerator

Responsible for:

- analysing ExecutionResult
- determining investigation status
- summarising findings
- collecting evidence
- generating recommendations

The generator owns all reporting business logic.

### InvestigationFormatter

Responsible only for presentation.

Supported outputs may include:

- Console
- Markdown
- HTML
- PDF
- REST responses
- Slack notifications

The formatter must never contain business logic.

---

## Resulting Architecture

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

## Consequences

### Positive

- Clear separation between execution and reporting.
- Tool failures become reportable instead of terminating execution.
- Multiple presentation formats can reuse the same report.
- Supports future AI-assisted diagnosis.
- Enables richer investigation summaries without changing execution logic.

### Negative

- Introduces one additional application layer.
- Report generation becomes another stage to maintain and test.

---

## Future Evolution

The reporting layer may later include:

- Root cause analysis
- AI-generated investigation summaries
- Confidence scoring
- Incident severity classification
- Recommended remediation steps
- Links to operational runbooks
- Evidence correlation across multiple tools
- Timeline generation

The Execution Engine should remain unaware of these responsibilities.

---

## Alternatives Considered

### Reporting inside Execution Engine

Rejected.

This mixes execution with presentation concerns and violates separation of
responsibilities.

### Formatting directly from ToolResult

Rejected.

Individual ToolResults do not provide sufficient context to generate a complete
investigation summary.

---

## References

- ADR-003 Domain Driven Pipeline
- ADR-004 Abstraction First
- ADR-007 Ports and Adapters
- ADR-008 Graph Foundation