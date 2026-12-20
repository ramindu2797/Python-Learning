# Phase 9 — Building AI agents

**Weeks 58–71 · ~71 sessions (+7 optional ★)** · install first: `pip install -r requirements/phase09_agents.txt`

This is the phase your job is about. You'll build LLM applications and agents **from scratch first** — the API calls, the tool-calling loop, memory, retrieval, evals and guardrails — and only then map what you built onto frameworks and protocols (LangGraph, MCP). After this, agent code written by you, your team or a coding agent will read like ordinary Python.

## Offline first, real models second

Every practice notebook runs **offline** using `support/fakes.py`: a fake LLM client with the same shape as the Anthropic SDK (`client.messages.create(...)` → `response.content`, `stop_reason`, `usage`). Scripted fakes make the plumbing testable and free. Cells marked **"real model"** run the same code against a real API when you've set a key.

**API keys:** copy `.env.example` to `.env` in this folder and fill in a key. `.env` is git-ignored. The notebooks load it with `python-dotenv`. The course uses the **Anthropic** SDK in examples (your team may use another provider — the lessons point out the OpenAI equivalents; the ideas are identical). Cheap models are plenty for every exercise; set a monthly spend limit in your provider console.

| # | Lesson | Practice | Sessions |
|---|---|---|---|
| | **A. Foundations** | | |
| 9.01 | [How LLMs work — for engineers](9.01_how_llms_work/9.01_how_llms_work_lesson.ipynb) | [practice](9.01_how_llms_work/9.01_how_llms_work_practice.ipynb) | 3 |
| 9.02 | [HTTP APIs, retries and backoff](9.02_http_apis/9.02_http_apis_lesson.ipynb) | [practice](9.02_http_apis/9.02_http_apis_practice.ipynb) | 3 |
| 9.03 | [Async Python](9.03_async_python/9.03_async_python_lesson.ipynb) | [practice](9.03_async_python/9.03_async_python_practice.ipynb) | 4 |
| 9.04 | [Calling an LLM API](9.04_calling_llm_apis/9.04_calling_llm_apis_lesson.ipynb) | [practice](9.04_calling_llm_apis/9.04_calling_llm_apis_practice.ipynb) | 3 |
| 9.05 | [Prompt engineering as engineering](9.05_prompt_engineering/9.05_prompt_engineering_lesson.ipynb) | [practice](9.05_prompt_engineering/9.05_prompt_engineering_practice.ipynb) | 4 |
| 9.06 | [Structured outputs](9.06_structured_outputs/9.06_structured_outputs_lesson.ipynb) | [practice](9.06_structured_outputs/9.06_structured_outputs_practice.ipynb) | 3 |
| | **B. Agents** | | |
| 9.07 | [Tool calling and the agent loop](9.07_tool_calling_agent_loop/9.07_tool_calling_agent_loop_lesson.ipynb) | [practice](9.07_tool_calling_agent_loop/9.07_tool_calling_agent_loop_practice.ipynb) | 5 |
| 9.08 | [Workflows vs agents: the core patterns](9.08_workflow_patterns/9.08_workflow_patterns_lesson.ipynb) | [practice](9.08_workflow_patterns/9.08_workflow_patterns_practice.ipynb) | 4 |
| 9.09 | [Memory and state](9.09_memory_state/9.09_memory_state_lesson.ipynb) | [practice](9.09_memory_state/9.09_memory_state_practice.ipynb) | 3 |
| | **C. Knowledge** | | |
| 9.10 | [Retrieval-augmented generation I](9.10_rag_basics/9.10_rag_basics_lesson.ipynb) | [practice](9.10_rag_basics/9.10_rag_basics_practice.ipynb) | 4 |
| 9.11 | [RAG II: hybrid search, reranking, evaluation](9.11_rag_advanced/9.11_rag_advanced_lesson.ipynb) | [practice](9.11_rag_advanced/9.11_rag_advanced_practice.ipynb) | 4 |
| | **D. Quality and safety** | | |
| 9.12 | [Evals](9.12_evals/9.12_evals_lesson.ipynb) | [practice](9.12_evals/9.12_evals_practice.ipynb) | 4 |
| 9.13 | [Guardrails and security](9.13_guardrails_security/9.13_guardrails_security_lesson.ipynb) | [practice](9.13_guardrails_security/9.13_guardrails_security_practice.ipynb) | 3 |
| | **E. Ecosystem and production** | | |
| 9.14 | [MCP — the Model Context Protocol](9.14_mcp/9.14_mcp_lesson.ipynb) | [practice](9.14_mcp/9.14_mcp_practice.ipynb) | 3 |
| 9.15 | [Agent frameworks: LangGraph](9.15_frameworks_langgraph/9.15_frameworks_langgraph_lesson.ipynb) | [practice](9.15_frameworks_langgraph/9.15_frameworks_langgraph_practice.ipynb) | 3 |
| 9.16 | [Multi-agent systems](9.16_multi_agent/9.16_multi_agent_lesson.ipynb) | [practice](9.16_multi_agent/9.16_multi_agent_practice.ipynb) | 3 |
| 9.17 | [Observability, cost and latency](9.17_observability_cost/9.17_observability_cost_lesson.ipynb) | [practice](9.17_observability_cost/9.17_observability_cost_practice.ipynb) | 3 |
| 9.18 | [Serving agents with FastAPI](9.18_serving_fastapi/9.18_serving_fastapi_lesson.ipynb) | [practice](9.18_serving_fastapi/9.18_serving_fastapi_practice.ipynb) | 3 |
| 9.19 | [Reasoning models and context engineering](9.19_reasoning_and_context_engineering/9.19_reasoning_and_context_engineering_lesson.ipynb) | [practice](9.19_reasoning_and_context_engineering/9.19_reasoning_and_context_engineering_practice.ipynb) | 3 |
| 9.20 | [Multimodal inputs: images and PDFs ★](9.20_multimodal_inputs/9.20_multimodal_inputs_lesson.ipynb) | [practice](9.20_multimodal_inputs/9.20_multimodal_inputs_practice.ipynb) | 3 |
| 9.21 | [Agents that act: code execution, computer and browser use ★](9.21_agents_that_act/9.21_agents_that_act_lesson.ipynb) | [practice](9.21_agents_that_act/9.21_agents_that_act_practice.ipynb) | 4 |
| 9.22 | [Evaluating agents](9.22_evaluating_agents/9.22_evaluating_agents_lesson.ipynb) | [practice](9.22_evaluating_agents/9.22_evaluating_agents_practice.ipynb) | 3 |
| ✔ | [Checkpoint 9 — a financial analyst agent](checkpoint/checkpoint9_analyst_agent.md) | [checkpoint/checkpoint9_check.ipynb](checkpoint/checkpoint9_check.ipynb) | 6 |

Data used: `company_financials.csv`, and `data/docs/` — eight policy documents of a fictional lender, *Kelani Credit*, with a labelled question set for retrieval evals.

**Solutions:** `solutions/` holds a solved copy of every notebook, plus `solutions/analyst_agent/` — the reference package for Checkpoint 9 (look only after you've passed the check with your own). Running the 9.14 solution notebook writes a reference `kelani_mcp_server.py` next to it.

## Done when

You can build, from a blank folder, an agent that calls tools, retrieves from documents with citations, validates its outputs, refuses unsafe actions, is measured by an eval suite, is traced and costed, and is served over HTTP — and you can explain how each piece maps onto LangGraph and MCP.
