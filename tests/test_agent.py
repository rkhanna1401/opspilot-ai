import pytest
from fakes import NS, FakeApps, FakeCore, ScriptedModel, WordEmbeddings, call, deployment, pod
from langchain_core.messages import ToolMessage

from opspilot.agent import MAX_ROUNDS, build_agent
from opspilot.api import run
from opspilot.cluster import Cluster
from opspilot.knowledge import build_index, load_chunks
from opspilot.models import Evidence, Report
from opspilot.tools import make_tools

DONE = {"content": "I know enough."}


@pytest.fixture
def tools():
    crashing = pod("api-1", {"app": "api"}, restarts=4, waiting="CrashLoopBackOff", ended=("Error", 1))
    core = FakeCore([crashing], logs={"api-1": "starting\nFATAL:  DATABASE_URL is not set"})
    index = build_index(load_chunks(), WordEmbeddings(), location=":memory:", collection_name="test")
    return make_tools(Cluster(FakeApps(deployment("api")), core, NS), index)


def make_report(evidence=(), runbooks=(), confidence="high"):
    return Report(
        category="crash_loop",
        summary="s",
        root_cause="r",
        evidence=[Evidence(source=s, quote=q) for s, q in evidence],
        runbooks=list(runbooks),
        next_steps=[],
        confidence=confidence,
    )


def test_investigation_streams_its_steps_and_ends_with_a_report(tools):
    model = ScriptedModel(
        [
            call("describe_deployment", name="api"),
            call("get_logs", name="api"),
            call("search_runbooks", query="CrashLoopBackOff restart"),
            DONE,
        ],
        make_report(
            [("get_logs", "FATAL: DATABASE_URL is not set")], ["[crash-loop.md] Crash loop - Find the cause"]
        ),
    )
    events = list(run(build_agent(model, tools), "Why is api failing?"))
    assert [e.get("tool") for e in events] == ["describe_deployment", "get_logs", "search_runbooks", None]
    report = events[-1]["report"]
    assert report["evidence"][0]["quote"] == "FATAL: DATABASE_URL is not set"
    assert report["runbooks"] == ["crash-loop.md"]
    assert report["confidence"] == "high"


def test_invented_evidence_and_runbooks_are_removed(tools):
    invented = make_report(
        [
            ("get_logs", "disk full"),
            ("get_logs", " "),
            ("get_events", "FATAL: DATABASE_URL is not set"),  # real text, but from another tool
        ],
        ["made-up.md", "crash-loop.md"],  # crash-loop.md exists, but was never retrieved
    )
    model = ScriptedModel([call("get_logs", name="api"), DONE], invented)
    report = list(run(build_agent(model, tools), "Why?"))[-1]["report"]
    assert report["evidence"] == []
    assert report["runbooks"] == []
    assert report["confidence"] == "low"


def test_no_tools_needed_means_a_plain_answer(tools):
    model = ScriptedModel([{"content": "Hello! Ask me about a deployment."}])
    events = list(run(build_agent(model, tools), "hi"))
    assert events == [{"type": "answer", "text": "Hello! Ask me about a deployment."}]


def test_a_model_that_never_stops_is_stopped(tools):
    model = ScriptedModel([call("list_deployments")], make_report())
    events = list(run(build_agent(model, tools), "Why?"))
    assert sum(e["type"] == "step" for e in events) == MAX_ROUNDS
    assert events[-1]["type"] == "report"


def test_a_failed_tool_is_reported_to_the_model_and_is_not_evidence(tools):
    model = ScriptedModel(
        [call("get_logs", name="nope"), DONE],
        make_report([("get_logs", "Kubernetes answered 404 Not Found.")]),
    )
    report = list(run(build_agent(model, tools), "Why?"))[-1]["report"]
    seen = [m for m in model.report_prompt if isinstance(m, ToolMessage)]
    assert seen[0].text == "Kubernetes answered 404 Not Found."
    assert report["evidence"] == []
