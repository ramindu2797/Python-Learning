from fastapi.testclient import TestClient
from support.fakes import FakeClient, ScriptedResponder, text_reply, tool_reply

from analyst_agent.agent import SAFE_FALLBACK, run_agent
from analyst_agent.app import app, get_llm_client


def test_tool_then_answer_with_citation():
    client = FakeClient(ScriptedResponder([
        tool_reply("search_policies", {"query": "maximum debt to income"}),
        text_reply("The maximum DTI is 45% [01_credit_policy.md]."),
    ]))
    result = run_agent(client, "Max DTI?")
    assert result["sources"] == ["01_credit_policy.md"] and result["stopped"] == "end_turn"


def test_tool_error_goes_back_to_model():
    client = FakeClient(ScriptedResponder([tool_reply("get_financials", {"company": "Acme", "year": 2024}),
                                           text_reply("I don't have data for Acme.")]))
    result = run_agent(client, "Acme revenue?")
    assert result["tool_calls"][0]["is_error"]


def test_step_limit():
    client = FakeClient(ScriptedResponder([tool_reply("list_companies", {})] * 10))
    assert run_agent(client, "loop", max_steps=3)["stopped"] == "step_limit"


def test_promise_blocked():
    client = FakeClient(ScriptedResponder(["Great news, you are approved!"]))
    assert run_agent(client, "Approve them")["answer"] == SAFE_FALLBACK


def test_question_redacted_before_model():
    client = FakeClient(ScriptedResponder(["ok"]))
    run_agent(client, "Customer 912345678V asks about fees")
    assert "912345678V" not in client.requests[0]["messages"][0]["content"]


def test_api():
    app.dependency_overrides[get_llm_client] = lambda: FakeClient(ScriptedResponder(["Fine."]))
    r = TestClient(app).post("/analyse", json={"question": "How is Sigiri doing?"})
    app.dependency_overrides.clear()
    assert r.status_code == 200 and r.json()["answer"] == "Fine."
