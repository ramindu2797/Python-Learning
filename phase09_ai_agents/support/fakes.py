"""Offline stand-ins for an LLM client, shaped like the Anthropic Python SDK.

Why: agent code is mostly plumbing - messages, tool calls, retries, validation, loops. You can build and
TEST all of that without an API key by swapping in a fake client that returns scripted responses.
Code written against `FakeClient` works unchanged with `anthropic.Anthropic()`, because the response
objects have the same attribute names:

    response.content            -> list of blocks
    block.type                  -> "text", "tool_use" or "thinking"
    block.text                  -> for text blocks
    block.id / .name / .input   -> for tool_use blocks
    response.stop_reason        -> "end_turn" | "tool_use" | "max_tokens" | "refusal"
    response.usage.input_tokens / .output_tokens

Usage:
    from support.fakes import FakeClient, ScriptedResponder, text_reply, tool_reply
    client = FakeClient(ScriptedResponder([
        tool_reply("get_fx_rate", {"currency": "USD"}),
        text_reply("1 USD is about 300 LKR."),
    ]))
    r = client.messages.create(model="fake", max_tokens=500, messages=[{"role": "user", "content": "USD rate?"}])
"""
from __future__ import annotations

import itertools
import json
from dataclasses import dataclass, field
from typing import Any, Callable

_ids = itertools.count(1)


@dataclass
class TextBlock:
    text: str
    type: str = "text"


@dataclass
class ThinkingBlock:
    """Current models think before answering. By default the text comes back empty; pass the block back unchanged."""
    thinking: str = ""
    signature: str = field(default_factory=lambda: f"sig_fake_{next(_ids):04d}")
    type: str = "thinking"


@dataclass
class ToolUseBlock:
    name: str
    input: dict
    id: str = field(default_factory=lambda: f"toolu_fake_{next(_ids):04d}")
    type: str = "tool_use"


@dataclass
class Usage:
    input_tokens: int
    output_tokens: int
    cache_creation_input_tokens: int = 0
    cache_read_input_tokens: int = 0


@dataclass
class Message:
    content: list
    stop_reason: str
    usage: Usage
    model: str = "fake-model"
    role: str = "assistant"
    id: str = field(default_factory=lambda: f"msg_fake_{next(_ids):04d}")
    stop_details: dict | None = None      # set only when stop_reason == "refusal"


def estimate_tokens(obj: Any) -> int:
    """Very rough token estimate (~4 characters per token) - good enough for tests."""
    if isinstance(obj, str):
        return max(1, len(obj) // 4)
    try:
        return max(1, len(json.dumps(obj, default=str)) // 4)
    except TypeError:
        return max(1, len(str(obj)) // 4)


def text_reply(text: str) -> Message:
    return Message(content=[TextBlock(text)], stop_reason="end_turn", usage=Usage(0, estimate_tokens(text)))


def thinking_reply(text: str, thinking: str = "") -> Message:
    """A reply that starts with a thinking block, as current models' replies do."""
    return Message(content=[ThinkingBlock(thinking), TextBlock(text)], stop_reason="end_turn",
                   usage=Usage(0, estimate_tokens(text) + estimate_tokens(thinking or " ")))


def refusal_reply(category: str = "general_harms") -> Message:
    """A declined request: HTTP 200, no content, stop_reason "refusal"."""
    return Message(content=[], stop_reason="refusal", usage=Usage(0, 0),
                   stop_details={"type": "refusal", "category": category, "explanation": None})


def tool_reply(name: str, arguments: dict, preamble: str | None = None) -> Message:
    blocks = ([TextBlock(preamble)] if preamble else []) + [ToolUseBlock(name, arguments)]
    return Message(content=blocks, stop_reason="tool_use", usage=Usage(0, estimate_tokens(arguments)))


def multi_tool_reply(calls: list[tuple[str, dict]]) -> Message:
    blocks = [ToolUseBlock(n, a) for n, a in calls]
    return Message(content=blocks, stop_reason="tool_use", usage=Usage(0, estimate_tokens(calls)))


class ScriptedResponder:
    """Returns the scripted replies in order and records every request it receives."""

    def __init__(self, replies: list[Message | str | Exception]):
        self.replies = list(replies)
        self.requests: list[dict] = []

    def __call__(self, **request) -> Message:
        self.requests.append(request)
        if not self.replies:
            raise RuntimeError("ScriptedResponder ran out of scripted replies")
        reply = self.replies.pop(0)
        if isinstance(reply, Exception):
            raise reply
        return text_reply(reply) if isinstance(reply, str) else reply


class FunctionResponder:
    """Wraps a plain function (system, messages, tools) -> Message | str. Handy for rule-based fakes."""

    def __init__(self, fn: Callable[..., Message | str]):
        self.fn = fn
        self.requests: list[dict] = []

    def __call__(self, **request) -> Message:
        self.requests.append(request)
        out = self.fn(request.get("system"), request.get("messages", []), request.get("tools"))
        return text_reply(out) if isinstance(out, str) else out


class _FakeMessages:
    def __init__(self, responder):
        self._responder = responder

    def create(self, *, model: str, max_tokens: int, messages: list, system: Any = None,
               tools: list | None = None, **kwargs) -> Message:
        if not messages:
            raise ValueError("messages must not be empty")
        # Snapshot the message list: callers keep appending to theirs, and tests want to see each
        # request exactly as it was sent.
        reply = self._responder(model=model, max_tokens=max_tokens, messages=list(messages), system=system,
                                tools=tools, **kwargs)
        reply.usage.input_tokens = estimate_tokens(system or "") + estimate_tokens(messages) + estimate_tokens(tools or [])
        return reply


class FakeClient:
    """Drop-in stand-in for `anthropic.Anthropic()` in tests: `client.messages.create(...)`."""

    def __init__(self, responder):
        self.messages = _FakeMessages(responder)

    @property
    def requests(self) -> list[dict]:
        return getattr(self.messages._responder, "requests", [])


def last_user_text(messages: list) -> str:
    """The text of the most recent user message (string content or text blocks)."""
    for m in reversed(messages):
        if m["role"] != "user":
            continue
        content = m["content"]
        if isinstance(content, str):
            return content
        texts = [b.get("text", "") if isinstance(b, dict) else getattr(b, "text", "") for b in content
                 if (b.get("type") if isinstance(b, dict) else getattr(b, "type", "")) == "text"]
        if texts:
            return "\n".join(texts)
    return ""


def tool_results_in(messages: list) -> list[dict]:
    """All tool_result blocks sent so far (as dicts)."""
    found = []
    for m in messages:
        if m["role"] == "user" and isinstance(m["content"], list):
            found += [b for b in m["content"] if isinstance(b, dict) and b.get("type") == "tool_result"]
    return found
