"""Assign categories to bank descriptions using keyword rules."""
import json
from pathlib import Path

UNCATEGORISED = "Uncategorised"


def load_rules(path: Path) -> dict:
    with open(path, encoding="utf-8") as f:
        rules = json.load(f)
    return {cat: [kw.upper() for kw in keywords] for cat, keywords in rules.items()}


def categorise(description: str, rules: dict) -> str:
    desc = description.upper()
    for category, keywords in rules.items():
        if any(kw in desc for kw in keywords):
            return category
    return UNCATEGORISED
