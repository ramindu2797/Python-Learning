# After the course

Fluency fades without use and keeps growing with it. A light, steady routine beats bursts.

## Keep the recall muscle

- **Two blank-file problems a week** (15–20 minutes each). Sources: your own `tracking/redo.md`, easy/medium problems on a practice site, or small tasks from work you'd otherwise hand to a coding agent.
- **Monthly rebuild:** pick one thing you built in the course (the agent loop, the chunker, a training loop) and rebuild it from memory. Compare with your old version.
- **Keep `patterns.md` alive** — add a line whenever you look something up twice.

## Work with coding agents like a senior engineer

1. Write the plan (the 5-step routine) *before* prompting the agent; give it the plan, the constraints and the tests you expect.
2. Ask for small, reviewable changes. Read every diff: correctness, edge cases, error handling, tests, security, and "would I have written it this way?"
3. Run the tests and the evals yourself; never merge on the agent's word.
4. When the agent does something you couldn't have written, stop and learn it — rebuild that piece yourself later.

## Where to go deeper

| Topic | Next step |
|---|---|
| Python itself | The official Python tutorial and library reference; *Fluent Python* (Ramalho) for the language in depth |
| Testing and design | pytest documentation; *Architecture Patterns with Python* (Percival & Gregory) |
| Data | the pandas user guide; Polars for larger-than-comfortable data; the Snowflake Snowpark Python docs |
| Machine learning | the scikit-learn user guide; *Hands-On Machine Learning* (Géron) |
| Deep learning | the official PyTorch tutorials; *Deep Learning* (Goodfellow et al.) for theory; Karpathy's "Neural Networks: Zero to Hero" videos for building from scratch |
| LLM apps and agents | your provider's API docs (tool use, structured outputs, prompt caching, evals); Anthropic's "Building effective agents" article; the MCP and LangGraph documentation |
| Production | FastAPI docs; OpenTelemetry basics; your company's deployment platform docs |

## A 3-month plan after Phase 10

- **Month 1:** add one feature to your capstone each week, eval-driven (baseline → change → re-eval).
- **Month 2:** rebuild the capstone's core with a different framework or provider and compare code size, cost and eval scores.
- **Month 3:** teach it — write a short internal guide or run a lunch session on one topic (evals, guardrails, MCP). Explaining is the final test of understanding.
