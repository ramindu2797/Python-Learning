# Checkpoint 5 — Ship your expense tool properly

Take your Checkpoint 3 expense-report CLI and turn it into something a teammate could install, run and trust. ~2 sessions (more if you find bugs — that's the point).

## Requirements

- [ ] **New repo layout** in a folder outside the course (e.g. `~/projects/expense-tool/`), with its own `git init`:
  - `pyproject.toml` with metadata, dependencies, a `dev` extra (pytest, ruff), and a `[project.scripts]` entry `expense-report = "expense_tool.cli:main"`
  - `src/expense_tool/` package with `__init__.py`, `__main__.py`, and your modules
  - `tests/`, `README.md`, `.gitignore`, `.env.example` (even if it only documents an optional `LOG_LEVEL`)
- [ ] `pip install -e ".[dev]"` works, after which both `expense-report --help` and `python -m expense_tool --help` work from **any** folder.
- [ ] **Tests** for every public function: date parsing (all three formats + a bad one), amount parsing, categorisation (first-match rule, `Uncategorised`), the summary grouping, and one end-to-end test that runs `main([...])` on a small fixture folder built in `tmp_path` and checks the output CSV and the WARNING count (use `caplog`).
- [ ] `ruff check .` and `ruff format --check .` pass with `select = ["E", "F", "W", "I", "B", "UP"]`; no type errors in VS Code at *basic* mode.
- [ ] **README** with: what it does, install, usage example, how to run tests.
- [ ] Work on a branch, open a **pull request** (push to a private GitHub repo), and review your own PR against the 5.05 checklist — leave at least three review comments on your own code, then address them.

## Pass

All boxes ticked. If writing tests revealed bugs in your Checkpoint 3 code, even better — note them in the PR description.
