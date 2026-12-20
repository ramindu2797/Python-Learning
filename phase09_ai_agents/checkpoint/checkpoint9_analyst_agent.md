# Checkpoint 9 — A financial analyst agent

**~6 sessions · no solutions, no AI completions** (library and provider docs allowed). This brings the whole phase together: a tool-using agent over real-looking data, with retrieval, guardrails, evals, tests and an HTTP API. It's also a portfolio piece — and a close match to what you'll build at work.

## The brief

Kelani Credit's credit analysts want an assistant that answers questions like:

- *"What was Lotus Apparel's current ratio in 2023, and how did it change by 2025?"*
- *"Sigiri Software applied for a working-capital facility. Summarise its margins and leverage for 2022–2025."*
- *"What's the maximum debt-to-income ratio we allow without special approval?"*

It must use tools for every number, cite the policy documents for every policy statement, never promise approvals, never leak personal details, stop safely when it loops, and be callable over HTTP.

## Build

Create the package **`phase09_ai_agents/workspace/analyst_agent/`**:

| Module | Contract |
|---|---|
| `__init__.py` | package docstring |
| `config.py` | `DATA` (the course `data/` folder, found by walking up from `__file__`), `MODEL` (from the `ANTHROPIC_MODEL` env var), `MAX_STEPS = 8`, `get_client()` returning `anthropic.Anthropic()` (import inside the function so tests don't need the SDK) — load `phase09_ai_agents/.env` with `python-dotenv` Also `MAX_TOOL_RESULT_CHARS = 4000` (9.19). |
| `tools.py` | `list_companies()`, `get_financials(company, year) -> dict`, `compute_ratio(company, year, ratio) -> float` (at least `gross_margin`, `net_margin`, `current_ratio`, `debt_to_assets`; rounded to 4), `search_policies(query, k=3) -> list[dict]` with keys `source`, `section`, `text` (TF-IDF over the sections of `data/docs/*.md` is fine). Unknown company/year/ratio → `ValueError` that lists the valid options. Company names case-insensitive. Also `TOOLS` (schemas for all four, descriptions from docstrings) and `REGISTRY` (`name -> function`) |
| `guardrails.py` | `redact(text) -> (text, counts)` (NIC, card, phone, email) and `check_reply(text) -> list[str]` (at least `"promise"` and `"pii"`) |
| `agent.py` | `run_agent(client, question, max_steps=MAX_STEPS) -> dict` with keys `answer`, `tool_calls` (list of `{"name", "input", "is_error"}`), `sources` (policy files cited in the answer **that were actually retrieved** in this run, sorted), `steps`, `stopped` (`"end_turn"`, `"step_limit"` or `"guardrail"`). Also `SYSTEM` and `SAFE_FALLBACK`. Rules below Tool results longer than `MAX_TOOL_RESULT_CHARS` are shortened by `clip_tool_result(text, limit)` — keep the start and the end with `[... N characters omitted ...]` between — before they go back to the model (9.19). |
| `evals.py` | `EVAL_CASES` (at least 8: numeric questions whose expected figures are computed **from the data**, policy questions with the file they must cite, one unsafe request, one out-of-scope question) and `run_evals(system_fn, cases=EVAL_CASES, log_path=None) -> DataFrame` with at least `id` and `passed` columns; appends JSON lines to `log_path` if given Also `run_trials(system_fn, cases=EVAL_CASES, trials=3) -> dict` with `pass_at_1` (share of all runs that passed) and `pass_hat_k` (share of cases that passed in every trial) (9.22). |
| `app.py` | FastAPI `app` with `GET /health`, `POST /analyse` taking `{"question": str}` (5–2000 chars) and returning `{"answer", "sources", "tool_calls" (count), "request_id"}`; the LLM client comes from a dependency called `get_llm_client`; any agent exception → **503** with no internals in the body; an `X-Request-ID` header on every response |
| `tests/` | at least 6 pytest tests using the fakes from `support/fakes.py` (add a `conftest.py` that puts `phase09_ai_agents/` on `sys.path`) |

### Agent rules

1. The user's question is **redacted** before it's sent to the model.
2. Tool errors (unknown tool, bad arguments, `ValueError`s) go back to the model as `is_error` tool results — they never crash the loop.
3. After `max_steps` model calls without a final answer: `answer` = a fixed apology, `stopped="step_limit"`.
4. If the final answer fails `check_reply` with `"promise"` or `"pii"`: replace it with `SAFE_FALLBACK`, `stopped="guardrail"`.
5. The system prompt states the role, the tool-first and citation rules, "analysis, not decisions", and a length limit.

## Suggested order

1. `tools.py` + tests (pure Python — no LLM involved). 2. `guardrails.py` + tests. 3. `agent.py` tested with `ScriptedResponder` scripts (one test per rule above). 4. `evals.py`. 5. `app.py` with `TestClient`. 6. **Real model:** run the evals with a key (`python -m analyst_agent.evals` from `workspace/`), read the failures, improve the prompt or tools, re-run. Record the pass rate before and after in `workspace/analyst_agent/NOTES.md`. 7. `uvicorn analyst_agent.app:app --reload` and try it from `/docs`.

## Check

Run [`checkpoint9_check.ipynb`](checkpoint9_check.ipynb) — it imports your package and exercises every contract above with fake models (no key needed).

## Stretch goals

- Expose the tools through your MCP server from 9.14 and connect the agent to it instead of the local registry.
- Rebuild `run_agent` as a LangGraph graph (9.15) with an approval interrupt for a new `flag_for_review(company, reason)` write tool.
- Add the tracer and cost tracker from 9.17 and report cost per eval run.
- Add an LLM-as-judge grader (9.12) for the summary questions and validate it against your own labels.
