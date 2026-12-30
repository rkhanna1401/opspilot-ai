import json

from fakes import ScriptedModel
from fastapi.testclient import TestClient

from opspilot.agent import build_agent
from opspilot.api import app, get_agent_factory


def post(factory, question):
    app.dependency_overrides[get_agent_factory] = lambda: factory
    try:
        response = TestClient(app).post("/api/investigations", json={"question": question})
    finally:
        app.dependency_overrides.clear()
    return response


def test_events_are_streamed_as_json_lines():
    response = post(lambda: build_agent(ScriptedModel([{"content": "Hello!"}]), []), "hi")
    assert [json.loads(line) for line in response.text.splitlines()] == [{"type": "answer", "text": "Hello!"}]


def test_setup_problems_reach_the_page_without_details():
    def broken():
        raise RuntimeError("secret internal address")

    response = post(broken, "hi")
    assert json.loads(response.text)["type"] == "error"
    assert "secret" not in response.text


def test_empty_question_is_rejected():
    assert post(None, "").status_code == 422
