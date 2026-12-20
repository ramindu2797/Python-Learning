# Capstone brief

Build an LLM-powered system that solves a realistic lending/finance problem end to end. It can be an agent (the model chooses tools in a loop) or a workflow (your code chooses the steps) — **justify the choice** in your design doc.

## Minimum scope

Whatever option you pick, the finished project has:

1. **A design doc** (`DESIGN.md`, from [the template](design_doc_template.md)) written *before* the code: the problem, users, inputs/outputs, architecture sketch, tools, data, risks, how you'll evaluate it.
2. **A Python package** with a clear module split (config, tools/data access, core logic, guardrails, evals, API) and type hints.
3. **Tools as plain, tested functions** — at least three, including at least one that reads the course data or your own synthetic data.
4. **Structured outputs** validated with Pydantic wherever the model's output feeds code.
5. **Retrieval** over at least one document set, with citations checked in code — *or* a written reason why the problem doesn't need it.
6. **Guardrails in code:** input redaction, tool permissions/limits, an output check, and a step or budget limit.
7. **An eval suite** of at least 20 cases — including edge cases, out-of-scope requests and at least one attack (prompt injection or a request for someone else's data) — with code graders, results logged as JSONL, and a baseline score recorded in `EVALS.md`.
8. **At least one improvement iteration:** change one thing (prompt, tool design, retrieval, model), re-run the evals, record before/after in `EVALS.md`.
9. **Tracing and cost:** spans per request and a cost estimate per eval run.
10. **An HTTP API** (FastAPI) with validation, a health check, a clean error on upstream failure, and in-process tests with a fake client.
11. **Tests:** at least 15 pytest tests that pass **without an API key** (fakes for the model).
12. **A `README.md`** that lets a colleague install, run the tests, run the evals and start the API in under ten minutes.

## Milestones (suggested)

| # | Milestone | Sessions | Evidence |
|---|---|---|---|
| M1 | Design doc + empty package skeleton + first failing test | 2 | `DESIGN.md`, `git log` |
| M2 | Tools and data access, fully tested (no LLM yet) | 3 | tests pass |
| M3 | Core agent/workflow with fake-model tests for every branch | 4 | tests pass |
| M4 | Eval suite + first real-model baseline | 3 | `EVALS.md` baseline |
| M5 | Guardrails + attack cases in the evals | 2 | attack cases pass |
| M6 | Improvement iteration | 2 | before/after table |
| M7 | Tracing, cost, API, README | 2 | `uvicorn` runs, API tests pass |

Keep a short `LOG.md`: one line per session — what you did, what blocked you, what you'd tell yourself tomorrow. Anything you had to look up twice goes into `tracking/patterns.md`.

## Demo (last session)

Record yourself (or present to a colleague) for 15 minutes:

1. The problem and who it's for (1 min)
2. Architecture — one diagram (2 min)
3. Live run of two normal requests and one attack (4 min)
4. Eval results and the improvement you made (4 min)
5. Known limitations and what you'd do next (2 min)
6. One piece of code you're proud of and one you'd rewrite (2 min)
