"""Run course notebooks headless and score each problem from its check()/expect() output.

Run from the course folder with the `pyfluent` environment active:

    python tools/run_checks.py --kind solutions --phase 0..7     # QA the answer keys
    python tools/run_checks.py --kind practice --module 1.06       # how is my own work doing?

Notebooks are executed with the same Python that runs this script and are never saved, so your
notebooks are not modified. Solutions run inside a temporary copy of the course, because some of
them write files (into workspace/, or with %%writefile).

Cells marked `# [needs-internet]` are skipped unless you pass --online.
"""

from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass, field
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
PROBLEM_HEADER = re.compile(r"^#{2,3}\s+(Problem|Task|Part)\b.*", re.MULTILINE)
INTERNET_MARK = "[needs-internet]"
COPY_IGNORE = shutil.ignore_patterns(".git", "review", "__pycache__", ".ipynb_checkpoints", ".pytest_cache", "runs")


# ----------------------------------------------------------------------------- data classes
@dataclass
class Problem:
    title: str
    passed: int = 0  # ✅ markers seen
    failed: int = 0  # ✗ / "keep going" markers seen
    errors: list[str] = field(default_factory=list)

    @property
    def status(self) -> str:
        if self.errors:
            return "error"
        if self.failed:
            return "fail"
        if self.passed:
            return "pass"
        return "unchecked"  # open-ended problem with no automatic check


@dataclass
class Result:
    path: Path
    module: str
    problems: list[Problem]
    setup_errors: list[str]

    @property
    def checked(self) -> list[Problem]:
        return [p for p in self.problems if p.status != "unchecked"]

    @property
    def all_pass(self) -> bool:
        return not self.setup_errors and bool(self.checked) and all(p.status == "pass" for p in self.checked)


# ----------------------------------------------------------------------------- finding notebooks
def parse_phases(spec: str | None) -> set[int] | None:
    """'1' -> {1}; '0..7' -> {0..7}; '1,3' -> {1, 3}; None -> all."""
    if not spec:
        return None
    out: set[int] = set()
    for part in spec.split(","):
        if ".." in part:
            lo, hi = part.split("..")
            out.update(range(int(lo), int(hi) + 1))
        else:
            out.add(int(part))
    return out


def module_id(nb: Path) -> str:
    """'1.06' for module notebooks, 'checkpoint1' for checkpoint notebooks."""
    if nb.parent.name in ("checkpoint", "solutions"):
        return nb.stem.split("_")[0]
    return nb.parent.name.split("_")[0]


def phase_of(nb: Path, root: Path) -> int:
    return int(nb.relative_to(root).parts[0][5:7])


def find_notebooks(
    root: Path, kind: str, phases: set[int] | None = None, modules: set[str] | None = None
) -> list[Path]:
    if kind == "practice":
        found = [*root.glob("phase*/*/*_practice.ipynb"), *root.glob("phase*/checkpoint/*.ipynb")]
    else:
        found = [*root.glob("phase*/*/*_solutions.ipynb"), *root.glob("phase*/solutions/checkpoint*_solutions.ipynb")]
    found = sorted(set(found))
    if phases is not None:
        found = [p for p in found if phase_of(p, root) in phases]
    if modules:
        found = [p for p in found if module_id(p) in modules]
    return found


# ----------------------------------------------------------------------------- running
def _cell_text(cell) -> str:
    parts = []
    for out in cell.get("outputs", []):
        if out.get("output_type") == "stream":
            parts.append("".join(out.get("text", "")))
        elif out.get("output_type") in ("execute_result", "display_data"):
            parts.append("".join(out.get("data", {}).get("text/plain", "")))
    return "".join(parts)


def _cell_error(cell) -> str | None:
    for out in cell.get("outputs", []):
        if out.get("output_type") == "error":
            return f"{out.get('ename')}: {out.get('evalue')}"[:200]
    return None


def score(nb) -> tuple[list[Problem], list[str]]:
    """Split executed cells into problems and count check markers in their output.

    Notebooks without Problem/Task headers (e.g. checkpoint check notebooks) are scored as one item.
    """
    has_headers = any(c.cell_type == "markdown" and PROBLEM_HEADER.search(c.source) for c in nb.cells)
    problems: list[Problem] = []
    setup_errors: list[str] = []
    current: Problem | None = None
    if not has_headers:
        current = Problem("all checks")
        problems.append(current)
    for cell in nb.cells:
        if cell.cell_type == "markdown":
            m = PROBLEM_HEADER.search(cell.source)
            if m:
                current = Problem(m.group(0).lstrip("#").strip())
                problems.append(current)
            continue
        text, err = _cell_text(cell), _cell_error(cell)
        if current is None:
            if err:
                setup_errors.append(err)
            continue
        current.passed += text.count("✅")
        current.failed += text.count("✗") + text.count("keep going")
        if err:
            current.errors.append(err)
    return problems, setup_errors


def run_notebook(path: Path, timeout: int = 600, online: bool = False, kernel: str = "python3") -> Result:
    import nbformat
    from nbclient import NotebookClient

    if sys.platform == "win32":  # pyzmq needs a selector event loop; avoids a warning per notebook
        import asyncio
        import warnings

        with warnings.catch_warnings():
            warnings.simplefilter("ignore", DeprecationWarning)
            asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

    os.environ.setdefault("PYTHONWARNINGS", "ignore")  # kernels inherit this: keeps library warnings out of the report
    nb = nbformat.read(path, as_version=4)
    for cell in nb.cells:
        if cell.cell_type == "code" and INTERNET_MARK in cell.source and not online:
            cell.source = "# skipped by run_checks.py: needs internet (use --online)"
    client = NotebookClient(
        nb, timeout=timeout, kernel_name=kernel, allow_errors=True, resources={"metadata": {"path": str(path.parent)}}
    )
    try:
        # notebook output arrives over ZMQ; the kernel's own console only carries shutdown noise
        client.execute(stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except Exception as e:  # kernel died, timeout, ...
        problems, setup = score(nb)
        return Result(path, module_id(path), problems, setup + [f"{type(e).__name__}: {str(e)[:200]}"])
    problems, setup = score(nb)
    return Result(path, module_id(path), problems, setup)


def _run_one(args):
    return run_notebook(*args)


def run_many(
    paths: list[Path], timeout: int = 600, online: bool = False, jobs: int = 4, kernel: str = "python3"
) -> list[Result]:
    if jobs <= 1 or len(paths) <= 1:
        return [run_notebook(p, timeout, online, kernel) for p in paths]
    with ProcessPoolExecutor(max_workers=jobs) as pool:
        return list(pool.map(_run_one, [(p, timeout, online, kernel) for p in paths]))


# ----------------------------------------------------------------------------- reporting
ICON = {"pass": "✅", "fail": "✗", "error": "💥", "unchecked": "·"}


def report(results: list[Result], root: Path, verbose: bool = False) -> None:
    for r in results:
        checked = r.checked
        n_pass = sum(p.status == "pass" for p in checked)
        if r.all_pass:
            flag = "✅"
        elif r.setup_errors or any(p.status == "error" for p in checked):
            flag = "💥"
        else:
            flag = "✗" if checked else "·"  # "·" = nothing automatically checkable
        print(
            f"{flag} {r.module:12} {n_pass:>2}/{len(checked):<2} checked problems pass   "
            f"{r.path.relative_to(root).as_posix()}"
        )
        for e in r.setup_errors:
            print(f"      setup error: {e}")
        for p in r.problems:
            if verbose or p.status in ("fail", "error"):
                detail = f" — {p.errors[0]}" if p.errors else ""
                print(f"      {ICON[p.status]} {p.title[:70]}{detail}")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--kind", choices=["solutions", "practice"], default="solutions")
    ap.add_argument("--phase", help="e.g. 1, 0..7 or 1,3")
    ap.add_argument("--module", action="append", help="module id like 1.06 or checkpoint1 (repeatable)")
    ap.add_argument("--timeout", type=int, default=600, help="seconds per cell (default 600)")
    ap.add_argument("--jobs", type=int, default=4, help="notebooks run in parallel (default 4)")
    ap.add_argument("--online", action="store_true", help="also run cells marked [needs-internet]")
    ap.add_argument("--kernel", default="python3", help="Jupyter kernel (default: the Python running this script)")
    ap.add_argument("-v", "--verbose", action="store_true", help="list every problem, not just failures")
    a = ap.parse_args(argv)

    root = REPO
    tmp = None
    if a.kind == "solutions":  # solutions may write files: run them in a throwaway copy
        tmp = Path(tempfile.mkdtemp(prefix="course_qa_"))
        root = tmp / REPO.name
        shutil.copytree(REPO, root, ignore=COPY_IGNORE)
    try:
        paths = find_notebooks(root, a.kind, parse_phases(a.phase), set(a.module or []))
        if not paths:
            print("No notebooks matched.")
            return 1
        print(f"Running {len(paths)} {a.kind} notebook(s)...\n")
        results = run_many(paths, a.timeout, a.online, a.jobs, a.kernel)
        report(results, root, a.verbose)
        bad = [r for r in results if not r.all_pass and (r.checked or r.setup_errors)]
        print(f"\n{len(results) - len(bad)}/{len(results)} notebooks fully passing.")
        return 1 if bad else 0
    finally:
        if tmp:
            shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())
