# OpsPilot AI

> An AI-powered Operations Platform for Kubernetes and Cloud Engineers

OpsPilot is an enterprise AI platform that helps DevOps and Platform Engineers investigate production issues using Large Language Models, Retrieval-Augmented Generation (RAG), and AI agents.

Unlike traditional chatbots, OpsPilot performs structured investigations by planning multi-step workflows, executing operational tools, collecting evidence, and generating actionable investigation reports.

---

# Why OpsPilot?

Modern production systems generate enormous amounts of operational data:

- Kubernetes resources
- Application logs
- Deployment events
- Internal documentation
- Runbooks
- Previous incidents

Finding the root cause often requires switching between multiple tools and manually correlating information.

OpsPilot automates this investigation process.

---

# Core Features

### AI Planning

- LLM-powered investigation planning
- Multi-step execution plans
- Structured workflow orchestration using LangGraph

---

### Kubernetes Investigation

- Cluster health analysis
- Deployment verification
- Pod inspection
- Event analysis

---

### Enterprise RAG

Search organizational knowledge including

- Runbooks
- Architecture documentation
- Operational guides

using LangChain and Qdrant.

---

### AI Diagnosis

Transform raw infrastructure evidence into

- Root cause analysis
- Operational findings
- Actionable recommendations

---

### Multi-Agent Architecture

OpsPilot is evolving toward a supervisor-based architecture where specialist agents collaborate on investigations while sharing a common execution engine and tool registry.

---

### Modern AI Engineering

Designed to showcase

- LangChain
- LangGraph
- MCP
- Checkpointing
- Azure OpenAI
- AWS Bedrock
- Clean Architecture
- Ports & Adapters
- Dependency Injection

---

# High-Level Architecture

```
                User Question
                      │
                      ▼
               Planner Agent
                      │
                      ▼
              Execution Plan
                      │
                      ▼
             Execution Engine
                      │
          ┌───────────┼───────────┐
          ▼           ▼           ▼
    Kubernetes      Logs      Documents
        Tool        Tool         Tool
          └───────────┼───────────┘
                      ▼
               Tool Results
                      ▼
              Diagnosis Engine
                      ▼
          Investigation Report
```

---

# Current Technology Stack

## AI

- OpenAI
- LangChain
- LangGraph

## Vector Database

- Qdrant

## Platform

- Kubernetes
- Docker

## Backend

- Python
- FastAPI

## Architecture

- Clean Architecture
- Domain-Driven Design
- Ports & Adapters

---

# Repository Structure

```
app/
├── application/
├── domain/
├── infrastructure/
├── tools/
├── graph/
├── presentations/
└── tests/
```

---

# Roadmap

## v0.6

- Enterprise Architecture
- Planner
- Execution Engine
- Kubernetes Investigation

## v0.7

- Logs Tool
- Diagnosis Engine
- REST API
- MCP Integration

## v0.8

- Supervisor Agent
- Cluster Health Agent
- Incident Investigation Agent
- Checkpointing

## v1.0

Production-ready AI Operations Platform

---

# Design Philosophy

OpsPilot is built with one objective:

> Build production-grade AI systems that are understandable, maintainable, testable, and extensible.


# Architecture

                    User

                     │

                     ▼

              Supervisor Agent

                     │

        ┌────────────┴────────────┐

        ▼                         ▼

Cluster Health Agent      Incident Agent

        │                         │

        └────────────┬────────────┘

                     ▼

              Execution Engine

                     ▼

               Tool Registry

        ┌────────┬──────────┬──────────┐

        ▼        ▼          ▼

 Kubernetes   Logs     Documents (RAG)

                     ▼

             Diagnosis Engine

                     ▼

         Investigation Report

                     ▼

          REST / CLI / MCP