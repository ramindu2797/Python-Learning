"""Aggregate categorised transactions and write the summary CSV."""
import csv
from pathlib import Path


def summarise(transactions):
    """Return rows of {month, category, total, count} sorted by month then category."""
    groups = {}
    for t in transactions:
        key = (t["date"].strftime("%Y-%m"), t["category"])
        total, count = groups.get(key, (0.0, 0))
        groups[key] = (total + t["amount"], count + 1)
    return [
        {"month": m, "category": c, "total": round(total, 2), "count": count}
        for (m, c), (total, count) in sorted(groups.items())
    ]


def write_summary(rows, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["month", "category", "total", "count"])
        writer.writeheader()
        for r in rows:
            writer.writerow({**r, "total": f"{r['total']:.2f}"})
