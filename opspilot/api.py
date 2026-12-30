"""HTTP API. One endpoint streams the investigation as JSON lines, so the page shows real progress."""

import json
import logging
from collections.abc import Iterator
from functools import cache
from typing import Annotated

from fastapi import Depends, FastAPI
from fastapi.responses import StreamingResponse
from langchain_openai import ChatOpenAI
from langgraph.graph.state import CompiledStateGraph
from pydantic import BaseModel, Field

from opspilot.agent import build_agent
from opspilot.cluster import Cluster
from opspilot.config import Settings
from opspilot.knowledge import open_index
from opspilot.tools import make_tools

log = logging.getLogger("uvicorn.error")
app = FastAPI(title="OpsPilot AI")


class Question(BaseModel):
    question: str = Field(min_length=1, max_length=1000)


@cache
def default_agent() -> CompiledStateGraph:
    settings = Settings()
    model = ChatOpenAI(
        model=settings.chat_model, api_key=settings.openai_api_key, base_url=settings.openai_base_url
    )
    cluster = Cluster.connect(settings.kube_context, settings.kube_namespace)
    return build_agent(model, make_tools(cluster, open_index(settings)))


def get_agent_factory():
    """Built on first use, inside the stream, so that a setup problem reaches the page as an error line."""
    return default_agent


@app.post("/api/investigations")
def investigate(body: Question, factory: Annotated[object, Depends(get_agent_factory)]) -> StreamingResponse:
    return StreamingResponse(_stream(factory, body.question), media_type="application/x-ndjson")


def run(agent: CompiledStateGraph, question: str) -> Iterator[dict]:
    """Yield a `step` per tool call, then one `report` or, when no tools were needed, one `answer`."""
    used_tools = False
    for update in agent.stream({"messages": [("user", question)], "report": None}, stream_mode="updates"):
        if "report" in update:
            yield {"type": "report", "report": update["report"]["report"].model_dump()}
        elif "investigate" in update:
            message = update["investigate"]["messages"][0]
            for call in message.tool_calls:
                used_tools = True
                yield {"type": "step", "tool": call["name"], "args": call["args"]}
            if not used_tools:
                yield {"type": "answer", "text": message.text}


def _stream(factory, question: str) -> Iterator[str]:
    try:
        for event in run(factory(), question):
            yield json.dumps(event) + "\n"
    except Exception:
        log.exception("Investigation failed")
        hint = "Investigation failed. Check the API key, Qdrant and the cluster; the server log has details."
        yield json.dumps({"type": "error", "text": hint}) + "\n"
