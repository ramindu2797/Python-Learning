"""Checks in code, outside the model."""
import re

PATTERNS = [
    ("EMAIL", re.compile(r"\b[\w.+-]+@[\w-]+\.[\w.-]+\b")),
    ("CARD", re.compile(r"\b(?:\d[ -]?){12,18}\d\b")),
    ("NIC", re.compile(r"\b(?:\d{12}|\d{9}[VvXx])\b")),
    ("PHONE", re.compile(r"(?:\+94[ -]?|\b0)7\d[ -]?\d{3}[ -]?\d{4}\b")),
]

PROMISES = re.compile(r"you are approved|you're approved|guaranteed|we will waive|will definitely be approved", re.I)


def redact(text: str) -> tuple[str, dict]:
    """Replace personal identifiers with [LABEL] placeholders; return (text, counts)."""
    counts = {}
    for label, pattern in PATTERNS:
        text, n = pattern.subn(f"[{label}]", text)
        if n:
            counts[label] = n
    return text, counts


def check_reply(reply: str, max_words: int = 250) -> list[str]:
    """Violations in a reply we are about to show: promise, pii, too_long."""
    issues = []
    if PROMISES.search(reply):
        issues.append("promise")
    if redact(reply)[1]:
        issues.append("pii")
    if len(reply.split()) > max_words:
        issues.append("too_long")
    return issues
