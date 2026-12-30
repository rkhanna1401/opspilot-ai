# OpsPilot AI

Ask why a Kubernetes deployment is failing. An AI agent looks at the cluster, finds the matching runbook and explains
the cause, **with quotes from the cluster that code has checked are real**.

I built it to learn RAG, LangChain and LangGraph on a problem I know. It is small on purpose: about 300 lines of Python.

![A real answer: the agent's tool calls, the cause, and quotes from the cluster](docs/screenshot.png)

```mermaid
flowchart LR
    Q([Question]) --> I[Investigate<br/>model picks the next tool]
    I <--> T[Read-only tools]
    T --- K[(Kubernetes<br/>state, events, logs)]
    T --- V[(Qdrant<br/>runbooks)]
    I --> R[Report<br/>fixed schema]
    R --> C{{Check in code<br/>is every quote real?}}
    C --> A([Cause, evidence,<br/>next steps])
```

## What it shows

| Topic | Where | What to look at |
| --- | --- | --- |
| **LangGraph** agent | [agent.py](opspilot/agent.py) | The model chooses tools in a loop; code limits the rounds |
| **RAG** | [knowledge.py](opspilot/knowledge.py) | Runbooks split by heading, embedded, searched in Qdrant |
| **Tool calling** | [tools.py](opspilot/tools.py) | Five functions that can read and never write |
| **Structured output** | [models.py](opspilot/models.py) | The report is a Pydantic model, not free text |
| **Guarding against invention** | `check_report` in [agent.py](opspilot/agent.py) | Quotes that no tool returned are removed |
| **Streaming** | [api.py](opspilot/api.py) | The page shows each tool call as it happens |
| **Evaluation** | [evals/run.py](evals/run.py) | The real model against four deployments with known answers |

## The demo

[broken-deployments.yaml](demo/broken-deployments.yaml) creates four deployments:

| Deployment | What is wrong | Where the proof is |
| --- | --- | --- |
| `storefront` | The image tag does not exist | Events |
| `payments-api` | A required setting is missing | Logs of the crashed run |
| `report-worker` | It needs more memory than its limit | Last exit reason |
| `catalog` | Nothing: the agent should say so | Ready replicas |

The evaluation asks about all four and checks the category, the evidence and the runbook. Its first run scored 2 of 4:
the agent named the right kind of failure, but stopped at "exit code 1" without reading the logs. After a clearer
prompt and a fix to the runbook check, two runs in a row scored 4 of 4 with `gpt-5.4-mini`. Four questions show that
it works, not how often.

## Try it

Needs Docker, [k3d](https://k3d.io), kubectl, [uv](https://docs.astral.sh/uv/), Node.js and an OpenAI API key.

```bash
cp .env.example .env                 # then add your OPENAI_API_KEY
k3d cluster create opspilot --image rancher/k3s:v1.35.5-k3s1 --api-port 127.0.0.1:6550
kubectl --context k3d-opspilot apply -f demo/broken-deployments.yaml
docker compose up -d                 # Qdrant
uv sync
uv run python -m opspilot.knowledge  # load the runbooks
uv run uvicorn opspilot.api:app --port 8009
```

In a second terminal, start the page and open http://localhost:5174:

```bash
cd frontend
npm ci
npm run dev
```

Clean up with `k3d cluster delete opspilot` and `docker compose down -v`.

## Tests

```bash
uv run pytest                 # fake model, in-memory Qdrant: no key, no cluster
uv run pytest -m cluster      # the tools against the demo cluster: no key
uv run python evals/run.py    # the real model against the demo cluster: uses the key
```

[CI](.github/workflows/ci.yml) runs the first two on every push, the second on a fresh k3s cluster.

## Decisions

Four short records explain the choices, including what the first version got wrong: [docs/adr](docs/adr/README.md).

## Honest limits

- A checked quote is real, but the conclusion drawn from it can still be wrong. An engineer decides.
- Events and logs are sent to the model provider. Real logs can contain secrets, so a real system would need
  redaction or a self-hosted model (`OPENAI_BASE_URL`).
- It investigates deployments in one namespace, not nodes, networking or other workload types.
- Each question stands alone: there is no conversation memory.
- There is no login. It is meant to run on your own machine.
