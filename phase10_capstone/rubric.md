# Capstone rubric

Score each row 0–3. Aim for **at least 2 everywhere**; a 3 is what a strong senior engineer would ship.

| Area | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| **Problem framing** | no design doc | doc written after the code | doc before code; goals and non-goals clear | doc also justifies workflow vs agent and lists risks with mitigations |
| **Code structure** | one big file | modules, but tangled responsibilities | clear modules, type hints, config separate | a colleague can find anything in 30 seconds; no dead code; ruff-clean |
| **Tools and data** | logic inside prompts | tools exist but untested | tools are tested plain functions with helpful errors | tool descriptions and schemas refined based on eval failures |
| **Structured outputs** | free text parsed with string hacks | JSON parsed without validation | Pydantic validation, failures handled | retries on validation failure, with tests |
| **Retrieval** (if used) | none/unjustified | retrieval without citations | citations validated in code | retrieval measured (hit rate / MRR) and improved |
| **Guardrails** | none | prompt-only rules | input redaction, tool limits, output check, step/budget limit in code | attack cases in the evals, all passing; audit log |
| **Evals** | none | a few manual checks | ≥20 cases, code graders, JSONL logs, baseline recorded | before/after iteration documented; judge validated against your labels |
| **Agent evaluation** (9.22) | answers only | outcome checks on one run per task | outcome **and** trajectory checks; several runs per task with pass@1 and pass^k | cost and latency per success tracked; a regression suite runs in CI (5.06) |
| **Tests** | none | some tests need a key or network | ≥15 offline tests with fakes, all passing | tests cover every branch of the loop and the API errors |
| **Observability and cost** | none | print statements | spans per request + cost per eval run | p50/p95 latency and cost per request reported, a budget enforced |
| **Serving** | none | API without validation | FastAPI with validation, health, clean 503, tests | request ids, auth for any customer data, streaming or rate limiting |
| **Documentation** | none | README exists | README gets a colleague running in <10 min | README + DESIGN + EVALS tell a coherent story, including limitations |
| **Your own recall** | copied large parts | heavy AI help on first drafts | wrote first drafts yourself, used AI only to review | you can rebuild any module from a blank file, explaining each line |

The last row is the one this course is really about. Test it honestly: pick a module at random, close it, and rewrite its core function from memory.
