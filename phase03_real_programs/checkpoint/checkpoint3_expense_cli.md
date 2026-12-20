# Checkpoint 3 — Expense report CLI

**~5 sessions · no lessons, no solutions, no AI completions.** You may look things up in the official Python docs.

## The task

Your bank exports statements as CSV files: `data/bank_exports/statement_2026_01.csv` … `_06.csv`. They're messy:

- amounts are quoted with thousands separators (`"2,990.00"`),
- dates come in three formats (`2026-01-05`, `05/01/2026`, `5 Jan 2026`),
- there are blank rows,
- some rows can't be parsed (an amount of `N/A`, a date of `pending`).

Build a command-line tool that turns them into a monthly spending summary by category.

```bash
python expense_report.py STATEMENTS_DIR --rules RULES_JSON --out SUMMARY_CSV [-v]
```

### Requirements

1. **Structure** — a folder `phase03_real_programs/workspace/expense_cli/` with **at least three modules** besides the entry script, for example:
   - `parsing.py` — reading statement files, parsing dates and amounts, a custom `ParseError`
   - `categorise.py` — loading `data/rules.json` and assigning a category to each description
   - `summary.py` — grouping by month and category, writing the output CSV
   - `expense_report.py` — `argparse`, logging setup, and `main(argv=None)` wiring it all together
2. **Parsing** — read every `statement_*.csv` in the folder (in name order). Skip blank rows silently. For any row whose date or amount can't be parsed, log a **WARNING** naming the file, the line number and the problem, and skip it. Never crash on bad data.
3. **Categorising** — `rules.json` maps a category to a list of keywords. A transaction gets the **first** category (in file order) that has a keyword contained in its description (case-insensitive); otherwise `Uncategorised`.
4. **Output** — a CSV with header `month,category,total,count`, one row per (month, category) present, sorted by month then category; `month` as `YYYY-MM`, `total` with exactly 2 decimals and no thousands separator.
5. **Logging** — use the `logging` module (no `print` for diagnostics). Finish with one INFO line saying how many transactions were processed and how many rows were skipped. `-v` switches on DEBUG messages.
6. **Exit codes** — 0 on success; 1 (with an ERROR log) if the statements folder doesn't exist.

### Before writing code

On paper (or in `workspace/expense_cli/PLAN.md`): list the modules, the functions in each, and each function's inputs and outputs. That plan is part of the checkpoint.

### Check your work

Run [`checkpoint3_check.ipynb`](checkpoint3_check.ipynb). It runs your CLI on the real exports and compares the result with the expected numbers.

Pass = all checks green, plan written first, at least three modules, no bare `except:`.
