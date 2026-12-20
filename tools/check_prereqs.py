"""Check that nothing is used before it is taught.

    python tools/check_prereqs.py            # whole course
    python tools/check_prereqs.py -v         # also list allowed previews

Every concept below has a *teaching module*. The checker scans the code in each lesson, each
answer key (solutions notebook) and each checkpoint, in course order, and reports any use of a
concept in a module that comes before the one that teaches it. It also reports core modules that
use something only a ★ (optional) module teaches.

Allowed, and not reported:
- the shared "Run this cell first" setup cell and check cells (given code you only run);
- any line containing `# preview:` (a labelled preview) or `# given:` (scaffold you only run).

To teach something new, add it to CONCEPTS with the module that teaches it.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from run_checks import REPO, module_id  # noqa: E402

# Optional (★) modules: core modules must not depend on what only these teach.
STAR = {"8.13", "8.14", "8.15", "8.16", "8.17", "9.20", "9.21"}


def _imports(*names):
    alt = "|".join(re.escape(n) for n in names)
    return rf"^\s*(import ({alt})\b|from ({alt})(\.\w+)* import)"


# (name, teaching module, regex applied to each code line)
CONCEPTS: list[tuple[str, str, str]] = [
    # Phase 1
    ("f-string", "0.01", r"(?<![\w.])f[\"']"),  # just-enough box in 0.01; full story in 1.01
    ("import a standard module", "1.01", r"^\s*(import|from) (math|random|time|statistics)\b"),
    ("def", "0.01", r"^\s*def \w+"),  # just-enough box in 0.01; full story in 1.02
    ("elif", "1.03", r"^\s*elif\b"),
    ("list basics (append/join)", "1.04", r"\.append\(|\"\s*\"\.join\(|'\s*'\.join\("),
    ("range / while", "1.05", r"\brange\(|^\s*while\b"),
    ("enumerate / zip", "1.05", r"\b(enumerate|zip)\("),
    ("dict methods", "1.07", r"\.(items|values|keys)\(\)|\.setdefault\("),
    ("set", "1.08", r"\bset\(|\.add\(|\bfrozenset\("),
    ("*args / **kwargs", "1.09", r"\*args|\*\*kwargs|\*\*\w+\)"),
    ("lambda", "1.09", r"\blambda\b"),
    ("key= functions", "1.09", r"\b(sorted|max|min|sort)\([^)]*key="),
    ("raise / try-except basics", "1.09", r"^\s*(raise|try:|except\b)"),
    ("type hints", "1.09", r"\)\s*->\s*\S|def \w+\([^)]*\w:\s*(int|float|str|bool|list|dict|tuple|set)\b"),
    ("comprehension", "1.10", None),  # handled by _is_comprehension
    # Phase 2
    ("collections", "2.02", _imports("collections")),
    ("heapq", "2.05", r"\bheapq\b"),
    ("bisect", "2.08", r"\bbisect\b"),
    # Phase 3
    ("open() / with", "3.02", r"\bopen\(|^\s*with\b"),
    ("pathlib", "3.02", r"\bPath\("),
    ("csv / json modules", "3.03", r"\b(csv|json)\.(load|loads|dump|dumps|reader|writer|DictReader|DictWriter)\("),
    ("exception chaining / finally", "3.04", r"\braise\b.*\bfrom\b|^\s*finally:"),
    ("custom exception class", "3.04", r"^\s*class \w+\(\w*(Error|Exception)\)"),
    ("datetime", "3.05", r"\bdatetime\b"),
    ("regular expressions", "3.05", r"\bre\.(search|match|fullmatch|findall|finditer|sub|split|compile)\("),
    ("itertools / functools", "3.05", _imports("itertools", "functools")),
    ("logging", "3.06", r"\blogging\.(getLogger|basicConfig|info|warning|error|debug)"),
    ("argparse / sys.argv", "3.07", r"\bargparse\b|\bsys\.argv\b"),
    ("subprocess", "3.07", r"\bsubprocess\."),
    # Phase 4
    ("class", "4.01", r"^\s*class \w+(?=[:(])(?!\(\w*(Error|Exception)\))"),
    (
        "@property / dunder methods",
        "4.02",
        r"^\s*@(property|\w+\.setter|total_ordering)\b"
        r"|def __(repr|str|eq|lt|le|gt|hash|len|getitem|iter|contains|call|add)__",
    ),
    ("inheritance / ABC", "4.03", r"\bfrom abc import\b|\(ABC\)|@abstractmethod|super\(\)"),
    ("dataclasses / typing module", "4.04", r"@dataclass|\bfrom typing import\b|\bfrom dataclasses import\b"),
    ("pydantic", "4.05", _imports("pydantic")),
    ("generators (yield)", "4.06", r"\byield\b"),
    ("decorators (general)", "4.07", None),  # handled by _decorator_module
    ("context managers (writing)", "4.08", r"__enter__|@contextmanager|\bcontextlib\b"),
    ("match statement", "4.09", r"^\s*match\s+[^=]+:\s*$"),
    ("enum", "4.09", _imports("enum")),
    ("Protocol", "4.09", r"\bProtocol\b"),
    ("PEP 695 generics", "4.09", r"^\s*(def|class) \w+\[|^\s*type \w+(\[[^\]]*\])?\s*="),
    ("yaml", "5.06", _imports("yaml")),
    # Phase 5+
    ("pytest", "5.02", _imports("pytest") + r"|\bpytest\.(raises|fixture|mark|approx)"),
    ("numpy", "6.01", _imports("numpy")),
    ("pandas", "6.02", _imports("pandas")),
    ("matplotlib", "6.05", _imports("matplotlib")),
    ("sqlite / SQL", "6.06", _imports("sqlite3")),
    ("scikit-learn", "7.01", _imports("sklearn")),
    ("statsmodels", "7.03", _imports("statsmodels")),
    ("xgboost / lightgbm", "7.10", _imports("xgboost", "lightgbm")),
    ("shap", "7.12", _imports("shap")),
    ("torch", "8.02", _imports("torch")),
    ("sentence-transformers", "8.10", _imports("sentence_transformers")),
    ("transformers / datasets", "8.11", _imports("transformers", "datasets")),
    ("httpx", "9.02", _imports("httpx")),
    ("async / await", "9.03", r"\basync (def|with|for)\b|\bawait\b|\basyncio\."),
    ("anthropic SDK", "9.04", _imports("anthropic")),
    ("rank_bm25", "9.11", _imports("rank_bm25")),
    ("mcp", "9.14", _imports("mcp")),
    ("langgraph", "9.15", _imports("langgraph")),
    ("fastapi", "9.18", _imports("fastapi")),
    ("base64 content blocks", "9.20", r"\bbase64\.(standard_)?b64"),
]

# Decorators that are taught before 4.07 (where decorators are explained in general).
DECORATOR_MODULE = {
    "property": "4.02",
    "total_ordering": "4.02",
    "abstractmethod": "4.03",
    "dataclass": "4.04",
    "staticmethod": "4.02",
    "classmethod": "4.02",
    "contextmanager": "4.08",
    "field_validator": "4.05",
    "model_validator": "4.05",
    "pytest": "5.02",
    "app": "9.18",
    "mcp": "9.14",
    "torch": "8.02",
    "beta_tool": "9.07",
}


def order(mid: str) -> tuple[int, int]:
    if mid.startswith("checkpoint"):
        return int(mid[10:]), 99
    major, minor = mid.split(".")
    return int(major), int(minor)


def _is_comprehension(line: str) -> bool:
    s = line.split("#", 1)[0].strip()
    if not s or s.startswith(("for ", "async for ")):
        return False
    return bool(re.search(r"[\[\{(][^\n]*?\bfor\b\s+[\w, ()]+\s+\bin\b", s))


def _decorator_module(line: str) -> str | None:
    m = re.match(r"^\s*@([\w]+)", line)
    if not m or re.match(r"^\s*@\w+\.setter", line):
        return None
    return DECORATOR_MODULE.get(m.group(1), "4.07")


def _is_given_cell(text: str) -> bool:
    return text.startswith("# ▶ Run this cell first") or bool(re.search(r"^\s*(check|expect)\(", text, re.M))


def notebooks_in_order(root: Path):
    items = []
    for p in root.glob("phase*/*/*.ipynb"):
        kind = (
            "lesson"
            if p.stem.endswith("_lesson")
            else "solutions"
            if p.stem.endswith("_solutions")
            else "checkpoint"
            if p.parent.name == "checkpoint"
            else None
        )
        if kind is None:
            continue  # practice stubs: their expected code lives in the solutions notebook
        mid = module_id(p)
        if not re.match(r"^(\d+\.\d+|checkpoint\d+)$", mid):
            continue
        items.append((order(mid), mid, kind, p))
    return sorted(items)


def scan(root: Path = REPO, verbose: bool = False) -> list[str]:
    problems: list[str] = []
    for _, mid, kind, path in notebooks_in_order(root):
        for i, cell in enumerate(json.loads(path.read_text(encoding="utf-8"))["cells"]):
            text = "".join(cell["source"])
            if cell["cell_type"] != "code" or _is_given_cell(text):
                continue
            for line in text.splitlines():
                allowed = "# preview:" in line or "# given:" in line
                code_part = line.split("#", 1)[0]  # comments may mention later concepts
                if not code_part.strip():
                    continue
                uses = []
                for name, teach, pat in CONCEPTS:
                    if name == "comprehension":
                        hit = _is_comprehension(code_part)
                    elif name == "decorators (general)":
                        dm = _decorator_module(code_part)
                        hit, teach = dm is not None, dm or teach
                    else:
                        hit = bool(re.search(pat, code_part))
                    if hit:
                        uses.append((name, teach))
                for name, teach in uses:
                    early = order(mid) < order(teach)
                    star_dep = teach in STAR and mid not in STAR and not mid.startswith("checkpoint")
                    if (early or star_dep) and not allowed:
                        why = "before it is taught" if early else "in a core module but only taught in ★"
                        problems.append(
                            f"{mid:11} {kind:10} [{i:>2}] {name!r} (taught in {teach}) used {why}: "
                            f"{line.strip()[:90]}  — {path.relative_to(root).as_posix()}"
                        )
                    elif (early or star_dep) and verbose:
                        print(f"  allowed preview {mid} [{i}] {name}: {line.strip()[:80]}")
    return problems


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("-v", "--verbose", action="store_true", help="also list allowed previews")
    a = ap.parse_args(argv)
    problems = scan(verbose=a.verbose)
    for p in problems:
        print(p)
    print(f"\n{len(problems)} prerequisite problem(s).")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
