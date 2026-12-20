"""Build a mixed review notebook from problems you've already done - interleaved, spaced practice.

Run from the course folder with the `pyfluent` environment active:

    python tools/make_review.py                 # 6 problems from finished modules + your redo list
    python tools/make_review.py --n 4           # fewer problems
    python tools/make_review.py --phase 1       # draw from a phase even if nothing is ticked yet
    python tools/make_review.py --seed 7        # reproducible pick

It writes review/review_YYYY-MM-DD.ipynb (git-ignored). Each problem comes with a blank stub and its
original check cell, copied from the practice notebook - never from the solutions.

Where problems come from: modules ticked in tracking/progress.md (see tools/progress.py) and every
row of tracking/redo.md. Redo problems are 3x as likely to be picked, modules you finished more than
a week ago 2x, and no module contributes more than 2 problems.
"""

from __future__ import annotations

import argparse
import copy
import datetime
import random
import re
import sys
import uuid
from dataclasses import dataclass
from pathlib import Path

import nbformat

sys.path.insert(0, str(Path(__file__).resolve().parent))
from progress import PROGRESS, entries  # noqa: E402
from run_checks import PROBLEM_HEADER, REPO, find_notebooks, module_id, parse_phases, phase_of  # noqa: E402

REDO = REPO / "tracking" / "redo.md"
OUT_DIR = REPO / "review"
# problems that need files on disk or the phase folder can't move into review/
NOT_PORTABLE = re.compile(r"workspace/|\bWORK\b|\bPKG\b|\bTARGET\b|Path\.cwd\(\)\.parent|\[needs-internet\]")
# functions, classes and UPPER_CASE constants a problem defines at the top level
DEF = re.compile(r"^(?:def|class)\s+(\w+)|^([A-Z][A-Z0-9_]*)\s*=(?!=)", re.MULTILINE)


@dataclass
class Problem:
    module: str  # "1.06"
    module_title: str  # "Lists"
    number: str | None  # "2" from "Problem 2 — ..."
    cells: list  # header markdown + stub + checks (practice copies)
    preamble: list  # notebook cells between the shared setup cell and Problem 1


def split_notebook(path: Path):
    nb = nbformat.read(path, as_version=4)
    cells = nb.cells
    title = cells[0].source.splitlines()[0].lstrip("# ").strip() if cells else path.stem
    module_title = re.sub(r"^[\d.]+\s*[—-]\s*", "", title)
    setup = cells[1] if len(cells) > 1 else None
    starts = [i for i, c in enumerate(cells) if c.cell_type == "markdown" and PROBLEM_HEADER.search(c.source)]
    if not starts:
        return setup, []
    preamble = cells[2 : starts[0]]
    raw = []
    for k, s in enumerate(starts):
        end = starts[k + 1] if k + 1 < len(starts) else len(cells)
        raw.append(cells[s:end])

    # names each problem defines, to drop problems whose checks need another problem's function
    defs = [{a or b for a, b in DEF.findall("\n".join(c.source for c in p if c.cell_type == "code"))} for p in raw]
    problems = []
    for k, pcells in enumerate(raw):
        text = "\n".join(c.source for c in pcells)
        if NOT_PORTABLE.search(text) or NOT_PORTABLE.search("\n".join(c.source for c in preamble)):
            continue
        if not any(c.cell_type == "code" and re.search(r"\b(check|expect)\(", c.source) for c in pcells):
            continue  # open-ended problems have nothing to check against
        others = set().union(*(d for j, d in enumerate(defs) if j != k)) - defs[k]
        code = "\n".join(c.source for c in pcells if c.cell_type == "code")
        if any(re.search(rf"\b{re.escape(name)}\b", code) for name in others):
            continue
        num = re.search(r"Problem\s+(\d+)", PROBLEM_HEADER.search(pcells[0].source).group(0))
        problems.append(Problem(module_id(path), module_title, num.group(1) if num else None, pcells, preamble))
    return setup, problems


def redo_items() -> set[tuple[str, str | None]]:
    """(module, problem number) pairs from redo.md rows like '| 2026-01-03 | 1.05 loops #5 compress | ...'."""
    items = set()
    if REDO.exists():
        for line in REDO.read_text(encoding="utf-8").splitlines():
            m = re.match(r"^\|([^|]*)\|\s*(\d+\.\d+)\b[^|#]*(?:#(\d+))?", line)
            if m and "__" not in m.group(1):  # skip the example row dated 2026-__-__
                items.add((m.group(2), m.group(3)))
    return items


def pick(problems: list[Problem], n: int, rng: random.Random, redo, finished_dates, today) -> list[Problem]:
    def weight(p: Problem) -> float:
        w = 1.0
        if (p.module, p.number) in redo or (p.module, None) in redo:
            w *= 3
        done = finished_dates.get(p.module)
        if done and (today - done).days > 7:
            w *= 2
        return w

    pool, chosen, per_module = list(problems), [], {}
    while pool and len(chosen) < n:
        p = rng.choices(pool, weights=[weight(q) for q in pool])[0]
        pool.remove(p)
        if per_module.get(p.module, 0) >= 2:
            continue
        per_module[p.module] = per_module.get(p.module, 0) + 1
        chosen.append(p)
    return chosen


def build(chosen: list[Problem], setup, today) -> nbformat.NotebookNode:
    nb = nbformat.v4.new_notebook()
    nb.metadata = {
        "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
        "language_info": {"name": "python"},
    }
    nb.cells.append(
        nbformat.v4.new_markdown_cell(
            f"# Review — {today.isoformat()}\n\n"
            f"{len(chosen)} problems from modules you've already done, in mixed order. Use the 5-step routine "
            "from memory — no lessons, no solutions. Anything you can't solve cleanly goes in `tracking/redo.md`.\n\n"
            "Run the setup cell first. Each problem that needs its module's setup has that cell right above it."
        )
    )
    nb.cells.append(copy.deepcopy(setup))
    for i, p in enumerate(chosen, 1):
        label = f"{p.module} {p.module_title}" + (f" — Problem {p.number}" if p.number else "")
        nb.cells.append(nbformat.v4.new_markdown_cell(f"---\n### Review {i} · from {label}"))
        for c in p.preamble:
            c = copy.deepcopy(c)
            if c.cell_type == "code":
                c.source = f"# setup from {p.module} - run me\n{c.source}"
            nb.cells.append(c)
        nb.cells.extend(copy.deepcopy(p.cells))
    for c in nb.cells:  # fresh notebook: unique ids, no stale outputs
        c["id"] = uuid.uuid4().hex[:8]
        if c.cell_type == "code":
            c.outputs, c.execution_count = [], None
    return nb


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--n", type=int, default=6, help="number of problems (default 6)")
    ap.add_argument("--phase", help="draw from these phases even if not ticked, e.g. 1 or 0..2")
    ap.add_argument("--seed", type=int, help="random seed for a reproducible pick")
    a = ap.parse_args(argv)

    today = datetime.date.today()
    progress = entries(PROGRESS.read_text(encoding="utf-8"))
    finished_dates = {}
    for mid, (ticked, date) in progress.items():
        if ticked:
            try:
                finished_dates[mid] = datetime.date.fromisoformat(date)
            except ValueError:
                finished_dates[mid] = today
    redo = redo_items()
    wanted_phases = parse_phases(a.phase) if a.phase else None
    wanted_modules = set(finished_dates) | {m for m, _ in redo}

    setup, pool = None, []
    for path in find_notebooks(REPO, "practice"):
        mid = module_id(path)
        if not ((wanted_phases is not None and phase_of(path, REPO) in wanted_phases) or mid in wanted_modules):
            continue
        s, problems = split_notebook(path)
        setup = setup or s
        pool.extend(problems)

    if not pool:
        print(
            "Nothing to review yet: no ticked modules in tracking/progress.md and nothing in tracking/redo.md.\n"
            "Run tools/progress.py after finishing a module, or pass --phase 1 to draw from a phase."
        )
        return 1

    chosen = pick(pool, a.n, random.Random(a.seed), redo, finished_dates, today)
    rng_order = random.Random(a.seed)
    rng_order.shuffle(chosen)
    nb = build(chosen, setup, today)

    OUT_DIR.mkdir(exist_ok=True)
    out = OUT_DIR / f"review_{today.isoformat()}.ipynb"
    k = 2
    while out.exists():
        out = OUT_DIR / f"review_{today.isoformat()}_{k}.ipynb"
        k += 1
    nbformat.write(nb, out)
    print(f"Wrote {out.relative_to(REPO).as_posix()} with {len(chosen)} problems:")
    for p in chosen:
        print(f"  {p.module} {p.module_title}" + (f" — Problem {p.number}" if p.number else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
