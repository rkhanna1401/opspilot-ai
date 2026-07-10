# ADR-009: Introduce Kubernetes Integration

## Status

Accepted

---

## Context

OpsPilot initially relied on mocked deployment verification.

To become a real DevOps platform, the Deployment Agent must interact with an actual Kubernetes cluster.

The Kubernetes Python SDK was selected as the integration mechanism.

---

## Decision

Introduce a Kubernetes abstraction following Clean Architecture.

Deployment Agent

↓

Kubernetes Tool

↓

BaseKubernetes Port

↓

KubernetesClient Adapter

↓

Kubernetes Python SDK

↓

Kubernetes Cluster

---

## Responsibilities

### BaseKubernetes

Defines Kubernetes capabilities exposed to the application.

### KubernetesClient

Translates OpsPilot requests into Kubernetes API calls.

### KubernetesTool

Business layer responsible for Kubernetes operations.

### VerifyDeploymentNode

Consumes KubernetesTool without knowledge of Kubernetes SDK.

---

## Supported Operations

- Deployment Status
- Rollout Status
- Pods
- Pod Details
- Events
- Nodes
- Namespaces

---

## Benefits

- SDK isolated in Adapter layer
- Easy testing
- Supports K3s, AKS, EKS and GKE
- Reusable across all future agents

---

## Future Work

- Services
- Ingress
- ConfigMaps
- Secrets
- Persistent Volumes
- Jobs
- CronJobs
- Logs