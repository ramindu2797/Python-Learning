"""Score your practice notebooks and tick finished modules in tracking/progress.md.

Run from the course folder with the `pyfluent` environment active:

    python tools/progress.py              # phases you've started, plus the one you're on
    python tools/progress.py --phase 1    # a specific phase (also 0..2 or 1,3)
    python tools/progress.py --dry-run    # report only, don't edit progress.md

A module is ticked (with today's date) when every automatically checked problem in its practice
notebook passes on a fresh run - the same as Restart -> Run All. Open-ended problems without a
check don't block the tick. Lines are never un-ticked and existing dates are never changed.
Modules with no automatic checks (0.04, 5.04, Checkpoint 0, the capstone) stay manual.
"""

from __future__ import annotations

import argparse
import datetime
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from run_checks import REPO, find_notebooks, parse_phases, report, run_many  # noqa: E402

PROGRESS = REPO / "tracking" / "progress.md"
LINE = re.compile(
    r"^- \[(?P<tick>[ x])\] (?:(?P<mod>\d+\.\d+)|Checkpoint (?P<cp>\d+))\b(?P<rest>.*?— date:)(?P<date>.*)$"
)


def entries(text: str) -> dict[str, tuple[bool, str]]:
    """module id -> (ticked, date) for every module/checkpoint line in progress.md."""
    out = {}
    for line in text.splitlines():
        m = LINE.match(line)
        if m:
            mid = m["mod"] or f"checkpoint{m['cp']}"
            out[mid] = (m["tick"] == "x", m["date"].strip())
    return out


def phase_of(mid: str) -> int:
    return int(mid.removeprefix("checkpoint").split(".")[0])


def default_phases(text: str) -> set[int]:
    """Every phase with a ticked line, plus the phase of the first unticked module."""
    ent = entries(text)
    phases = {phase_of(m) for m, (ticked, _) in ent.items() if ticked}
    first_open = next((m for m, (ticked, _) in ent.items() if not ticked), None)
    if first_open:
        phases.add(phase_of(first_open))
    return phases or {0}


def tick(text: str, finished: set[str], today: str) -> tuple[str, list[str]]:
    newline = "\r\n" if "\r\n" in text else "\n"
    changed, lines = [], []
    for line in text.splitlines():
        m = LINE.match(line)
        if m and m["tick"] == " ":
            mid = m["mod"] or f"checkpoint{m['cp']}"
            if mid in finished:
                date = m["date"].strip() or today
                line = f"- [x] {line[6 : m.start('date')]} {date}"
                changed.append(mid)
        lines.append(line)
    return newline.join(lines) + newline, changed


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--phase", help="e.g. 1, 0..2 or 1,3 (default: phases you've started)")
    ap.add_argument("--dry-run", action="store_true", help="don't edit progress.md")
    ap.add_argument("--timeout", type=int, default=600, help="seconds per cell (default 600)")
    ap.add_argument("--jobs", type=int, default=4, help="notebooks run in parallel (default 4)")
    ap.add_argument("-v", "--verbose", action="store_true", help="list every problem, not just failures")
    a = ap.parse_args(argv)

    text = PROGRESS.read_bytes().decode("utf-8")
    phases = parse_phases(a.phase) if a.phase else default_phases(text)
    paths = find_notebooks(REPO, "practice", phases)
    print(f"Scoring {len(paths)} practice notebook(s) in phase(s) {', '.join(map(str, sorted(phases)))}...\n")
    results = run_many(paths, a.timeout, online=False, jobs=a.jobs)
    report(results, REPO, a.verbose)

    finished = {r.module for r in results if r.all_pass}
    new_text, changed = tick(text, finished, datetime.date.today().isoformat())
    if not changed:
        print("\nNo new modules to tick.")
    elif a.dry_run:
        print(f"\nWould tick: {', '.join(changed)}  (dry run - progress.md unchanged)")
    else:
        PROGRESS.write_bytes(new_text.encode("utf-8"))
        print(f"\nTicked in tracking/progress.md: {', '.join(changed)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
