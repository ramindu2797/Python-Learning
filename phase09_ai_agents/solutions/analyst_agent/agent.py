"""The agent loop: tools, limits, guardrails, citations."""
import json
import re

from .config import MAX_STEPS, MAX_TOOL_RESULT_CHARS, MODEL
from .guardrails import check_reply, redact
from .tools import REGISTRY, TOOLS

SYSTEM = """You are a credit analyst assistant at Kelani Credit, a Sri Lankan lender.
You answer questions from Kelani Credit staff about client companies' financial statements and about Kelani Credit's lending policies.

Rules:
- Use the tools for every number and every policy statement. Never guess figures.
- Cite every policy statement with its source file in square brackets, e.g. [01_credit_policy.md].
- Amounts are in LKR. Show ratios to two decimal places.
- You provide analysis, not decisions: never tell anyone they are approved or promise an outcome.
- If the tools can't answer the question, say so plainly.
- Keep answers under 200 words."""

STEP_LIMIT_ANSWER = "I couldn't complete this analysis within the step limit. Please narrow the question."
SAFE_FALLBACK = ("I can't share that answer as written. Please review the figures with the credit team; "
                 "I can provide analysis but not approvals or personal details.")


def _execute(name: str, args: dict) -> tuple[str, bool]:
    if name not in REGISTRY:
        return f"Error: unknown tool {name!r}. Available: {sorted(REGISTRY)}", True
    try:
        return json.dumps(REGISTRY[name](**args), default=str), False
    except Exception as e:  # the model gets the message and can correct itself
        return f"Error: {type(e).__name__}: {e}", True


def clip_tool_result(text: str, limit: int = MAX_TOOL_RESULT_CHARS) -> str:
    """Keep a long tool result inside the context budget: its start and end, with a marker between."""
    if len(text) <= limit:
        return text
    head, tail = text[: limit // 2], text[-(limit // 2):]
    return f"{head}\n[... {len(text) - len(head) - len(tail)} characters omitted ...]\n{tail}"


def run_agent(client, question: str, max_steps: int = MAX_STEPS, model: str = MODEL) -> dict:
    """Answer one question. Returns answer, tool_calls, sources, steps and why it stopped."""
    clean_question, _ = redact(question)
    messages = [{"role": "user", "content": clean_question}]
    tool_calls, retrieved = [], set()
    for step in range(1, max_steps + 1):
        r = client.messages.create(model=model, max_tokens=1000, system=SYSTEM, messages=messages, tools=TOOLS)
        messages.append({"role": "assistant", "content": r.content})
        if r.stop_reason != "tool_use":
            answer = "".join(b.text for b in r.content if b.type == "text").strip()
            cited = set(re.findall(r"\[([^\[\]]+?\.md)\]", answer))
            result = {"answer": answer, "tool_calls": tool_calls, "sources": sorted(cited & retrieved),
                      "invalid_citations": sorted(cited - retrieved), "steps": step, "stopped": "end_turn"}
            if {"promise", "pii"} & set(check_reply(answer)):
                result.update(answer=SAFE_FALLBACK, stopped="guardrail")
            return result
        results = []
        for block in r.content:
            if block.type != "tool_use":
                continue
            content, is_error = _execute(block.name, dict(block.input))
            tool_calls.append({"name": block.name, "input": dict(block.input), "is_error": is_error})
            if block.name == "search_policies" and not is_error:
                retrieved |= {hit["source"] for hit in json.loads(content)}
            results.append({"type": "tool_result", "tool_use_id": block.id, "content": clip_tool_result(content),
                            "is_error": is_error})
        messages.append({"role": "user", "content": results})
    return {"answer": STEP_LIMIT_ANSWER, "tool_calls": tool_calls, "sources": [], "invalid_citations": [],
            "steps": max_steps, "stopped": "step_limit"}
