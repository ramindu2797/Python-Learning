"""Transaction helpers - the cleaned-up version of exercises/lint_me/messy.py."""
import json
from collections import defaultdict
from pathlib import Path


def load(path: str | Path) -> list[dict]:
    with open(path, encoding="utf-8") as f:          # file is now closed properly
        return json.load(f)


def summarise(txns: list[dict], categories: list[str] | None = None) -> dict[str, float]:
    """Total per category, optionally only for the given categories."""
    totals: dict[str, float] = defaultdict(float)
    for t in txns:
        if not categories or t["category"] in categories:
            totals[t["category"]] += t["amount"]
    return {k: round(v, 2) for k, v in totals.items()}


def describe(total: float) -> str:
    return f"total: {round(total, 2)}"


def biggest(totals: dict[str, float]) -> str | None:
    best = None
    for k in totals:
        if best is None or totals[k] > totals[best]:
            best = k
    return best


def summarise_all(txns: list[dict]) -> dict[str, float]:
    """Renamed: a second `summarise` used to shadow the first one."""
    return summarise(txns)
