# Workflows

This document describes the major execution workflows implemented by OpsPilot.

---

# Workflow Overview

OpsPilot currently supports the following workflows.

| Workflow | Status |
|----------|--------|
| Deployment Verification | ✅ |
| Deployment Investigation | ✅ |
| Cluster Health Investigation | ✅ |
| Incident Investigation | 🚧 |
| GitHub Investigation | 🚧 |

---

# Common Workflow

Every investigation follows the same lifecycle.

```
User Question
      │
      ▼
Planner
      │
      ▼
Execution Plan
      │
      ▼
Execution Engine
      │
      ▼
Tools
      │
      ▼
Execution Result
      │
      ▼
Report Generator
      │
      ▼
Investigation Report
```

---

# Deployment Verification

## Goal

Verify that a deployment has completed successfully.

---

## Planner Output

```
Get Deployment

↓

Get ReplicaSets

↓

Get Pods

↓

Get Events
```

---

## Expected Report

- Deployment Status
- Replica Health
- Pod Status
- Recent Events
- Recommendations

---

# Deployment Investigation

## Goal

Determine why a deployment is failing.

---

## Planner Output

```
Deployment

↓

Pods

↓

Logs

↓

Events

↓

Documents
```

---

## Expected Report

- Findings
- Evidence
- Root Cause
- Recommendations

---

# Cluster Health Investigation

## Goal

Assess overall cluster health.

---

## Planner Output

```
Default Namespace

↓

Kube-System Namespace

↓

Nodes

↓

Events

↓

Runbooks
```

---

## Example Investigation

Question

```
Is my Kubernetes cluster healthy?
```

Generated Plan

```
Get Pods

↓

Get Events

↓

Get Nodes

↓

Search Documents
```

---

## Possible Outcomes

Healthy

```
Pods Running

Events Clean

Nodes Ready
```

Warning

```
Some Pods Pending

Restart Count Increasing
```

Critical

```
API Server Unreachable

Node Not Ready

CrashLoopBackOff

ImagePullBackOff
```

---

# Investigation Lifecycle

```
Question

↓

Planning

↓

Execution

↓

Evidence Collection

↓

Report Generation

↓

Presentation
```

---

# Failure Handling

Tool failures never terminate investigations.

Instead

```
Tool Failure

↓

ToolResult(success=False)

↓

ExecutionResult

↓

Investigation Report
```

The objective is to maximize evidence collection.

---

# Future Workflows

Future investigations include:

- Incident Investigation
- Namespace Health
- Network Investigation
- Storage Investigation
- Certificate Investigation
- GitHub Pull Request Investigation
- CI/CD Pipeline Investigation
- Release Investigation
- Security Investigation
- Cost Investigation

All future workflows reuse the same architecture.

```
Planner

↓

Execution Engine

↓

Tools

↓

Reporting
```

Only the generated ExecutionPlan changes.

---

# Workflow Philosophy

OpsPilot is workflow-driven.

Every new capability is implemented as a new investigation workflow rather than
introducing a new execution engine.

This allows all workflows to share the same planner, execution engine, reporting
layer and infrastructure adapters while remaining independent at the planning
level.