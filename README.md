# Python: Zero to Fluent — course pack

A self-paced course that takes you from Python basics to building machine-learning models, deep-learning models and AI agents **from a blank file**. It is written for someone who already knows the statistics and ML theory, can *read* Python, but struggles to *write* it from scratch.

Start here, then read [`SETUP.md`](SETUP.md), then open [`phase00_setup/README.md`](phase00_setup/README.md).

---

## 1. The problem this course fixes

Reading code is **recognition**: the answer is in front of you and you check that it makes sense. Writing code is **recall**: you produce the answer from nothing. They are different skills — like following a proof versus writing one. Recall only grows by doing it: writing code into an empty cell, over and over, with fast feedback.

So every module in this pack ends with problems you solve in an empty cell, with AI autocomplete switched off, using the same five-step routine. Each practice notebook has **automatic checks** underneath every problem, so you know immediately whether your code works.

## 2. How a session works (≈20 minutes)

| Minutes | What you do |
|---|---|
| 0–3 | **Warm-up recall.** Re-solve one problem from an earlier session from memory — pick from `tracking/redo.md`, or generate a mixed sheet with `python tools/make_review.py`. |
| 3–10 | **Learn.** Open the module's `_lesson.ipynb` notebook. *Type* (never paste) the examples into a new cell below them rather than just running the given cells. Predict the output before running; change one thing and predict again. |
| 10–20 | **Solve.** Open the `_practice.ipynb` notebook in the same module folder and work the next problems using the routine below. |

Plan on **5 sessions a week**. Spare days are for catching up and re-solving old problems. Week numbers in each phase are a guide; the **checkpoint** at the end of each phase decides when you move on.

> **When the SnowPro exam is done**, move that time to Python. At 40 minutes a day the later phases take roughly half as long.

## 3. The 5-step routine (use it on every problem)

1. **Restate** the problem as a comment: what goes in, what comes out, and their types.
2. **Work 2–3 examples by hand**, including an edge case (empty input, zero, duplicates, one item).
3. **Plan in plain English** as numbered comments — as if explaining to a junior colleague. *This is the step most people skip, and it is where the thinking happens.*
4. **Translate one comment at a time** into code, running every few lines.
5. **Test** with your hand examples, then run the check cell, then ask: "what input would break this?"

Worked example — *given a list of transaction amounts, return the largest gap between consecutive transactions*:

```python
# 1. Restate: list of numbers in -> one number out (largest absolute difference between neighbours)
# 2. Examples: [10, 4, 9] -> 6 ; [5] -> 0 ; [] -> 0
# 3. Plan:
#    a. if fewer than 2 items, return 0
#    b. keep a variable 'biggest', starting at 0
#    c. walk positions 1..end, compare each item with the one before it
#    d. if that gap beats 'biggest', update 'biggest'
#    e. return 'biggest'
def largest_gap(amounts):
    if len(amounts) < 2:                              # a
        return 0
    biggest = 0                                       # b
    for i in range(1, len(amounts)):                  # c
        gap = abs(amounts[i] - amounts[i - 1])
        if gap > biggest:                             # d
            biggest = gap
    return biggest                                    # e
```

The code is just the plan with the English replaced. If you can write the plan, you can write the code — syntax is the easy part.

## 4. Practice rules

- **No AI completions while practising.** The included `.vscode/settings.json` switches inline suggestions off for this folder. Autocomplete finishing your lines is recognition pretending to be recall.
- **Type, never paste** — including the examples in the lessons.
- **Notebook hygiene:** before you call a notebook done, run **Restart → Run All**. If it fails, you were relying on cells run out of order.
- **Some phases need `.py` files.** Modules, imports, command-line scripts and pytest (Phases 3, 5 and later) only make sense as real files — the lessons say when.
- **15-minute stuck rule:** after 15 honest minutes, climb the hint ladder (section 6). Never jump straight to a solution.
- **Redo list:** any problem you needed help with goes into [`tracking/redo.md`](tracking/redo.md). Re-solve it from blank after ~3 days and again after ~2 weeks.
- **Pattern notebook:** one line per reusable idea in [`tracking/patterns.md`](tracking/patterns.md). By the end it's your personal cheat sheet.
- **Commit daily:** `git add . && git commit -m "1.05 loops: problems 1-4"`. Free git practice and a visible streak.

## 5. Roadmap

| Phase | Folder | Weeks* | Sessions | By the end you can… |
|---|---|---|---|---|
| 0 | `phase00_setup` | 0 | 4 | Run code in VS Code notebooks and scripts, read tracebacks, use the debugger and git |
| 1 | `phase01_foundations` | 1–6 | ~31 | Write small functions with conditionals, loops, strings, lists, dicts, sets and comprehensions; raise and catch basic errors |
| 2 | `phase02_patterns` | 7–14 | ~39 | Recognise the common problem patterns — including heaps, trees, graphs and dynamic programming — and solve interview-style problems unaided |
| 3 | `phase03_real_programs` | 15–19 | ~27 | Write multi-file programs that read files, parse text with regular expressions, handle errors and use the standard library |
| 4 | `phase04_oop_modern` | 20–26 | ~32 | Write classes, dataclasses, Pydantic models, generators, decorators and context managers; use pattern matching, enums, protocols and generics |
| 5 | `phase05_engineering` | 27–30 | ~22 | Structure, test, lint and ship a project with CI; supervise and review coding agents' work |
| 6 | `phase06_data_stack` | 31–36 | ~29 | Use NumPy and pandas fluently, plot with matplotlib, query SQL databases (SQLite, Snowflake, DuckDB) and use Polars |
| 7 | `phase07_machine_learning` | 37–48 | ~61 | Build, evaluate, tune and explain classical ML models (incl. GPs); calibrate them, quantify uncertainty and audit fairness |
| 8 | `phase08_deep_learning` | 49–57 | ~45 (+19 ★) | Build neural nets from scratch and in PyTorch, including CNNs, sequence models and a mini transformer; optionally, modern LLM architecture, post-training and generative models |
| 9 | `phase09_ai_agents` | 58–71 | ~71 (+7 ★) | Build LLM apps and agents from scratch: tool use, RAG, memory, context engineering, evals of answers and trajectories, guardrails, MCP, LangGraph, serving |
| 10 | `phase10_capstone` | 72–75 | ~20 | Design, build, evaluate and ship an agent project end to end |

\*At ~20 minutes a day, 5 days a week: about 17–18 months for the core path; the optional ★ modules in Phases 8–9 add about 5 weeks if you take them all. At 40 minutes a day (after your SnowPro exam) the core path takes roughly 9 months. Modules marked ★ are optional frontier topics — skip them on a first pass and come back later. Track where you are in [`tracking/progress.md`](tracking/progress.md).

## 6. Getting help without losing the learning — the hint ladder

When you ask an AI assistant for help while practising, climb one rung at a time and stop as soon as you're unstuck:

1. *"Which pattern or data structure fits this problem? Don't give code."*
2. *"Here is my plan in comments — what's wrong with it? Don't give code."*
3. *"Here is my code and the error — explain the bug, don't fix it."*
4. Open the reference solution (the module folder's `_solutions.ipynb`) → read it, **close it**, add the problem to `tracking/redo.md`, and re-solve from blank tomorrow.

For feedback on a working solution: *"Review this like a senior engineer: correctness, edge cases, readability, and what an idiomatic version would change. Don't rewrite it."*

## 7. What's in the pack

```text
python-zero-to-fluent/
├── README.md                ← you are here
├── SETUP.md                 ← Anaconda environment + VS Code setup
├── environment.yml          ← conda environment (Python 3.13) for the whole course
├── .vscode/settings.json    ← turns off AI inline suggestions for this folder
├── requirements/            ← extra packages per phase (ML, DL, agents)
├── tracking/                ← progress.md, redo.md, patterns.md
├── tools/                   ← progress.py, make_review.py, run_checks.py, check_prereqs.py (see below)
├── templates/               ← blank 5-step problem notebook
├── data/                    ← synthetic datasets used across phases (see data/README.md)
└── phaseNN_name/
    ├── README.md            ← phase overview, schedule, checkpoint
    ├── N.NN_module/         ← one folder per module, e.g. 1.06_lists/
    │   ├── N.NN_module_lesson.ipynb      ← the tutorial, examples as runnable cells
    │   ├── N.NN_module_practice.ipynb    ← problems + automatic checks
    │   └── N.NN_module_solutions.ipynb   ← reference solutions — only after you've tried (see the hint ladder)
    ├── checkpoint/          ← the end-of-phase test
    └── solutions/           ← checkpoint solutions and reference project code (some phases)
```

**Using a practice notebook:** run the first cell (it defines `check()`), then for each problem write your code in the stub cell and run the check cell under it. `✅ all passed` means you're done; `✗` lines show the input, what you returned and what was expected.

**Tip:** open the lesson and practice notebooks side by side (right-click the practice notebook's tab → *Split Right*).

**Tools** (run from the course folder in a terminal with `pyfluent` active):

| Command | What it does |
|---|---|
| `python tools/progress.py` | Runs your practice notebooks fresh (like Restart → Run All, without changing them) and ticks every module whose checked problems all pass in `tracking/progress.md`. `--dry-run` only reports. |
| `python tools/make_review.py` | Writes `review/review_<date>.ipynb`: 6 problems from modules you've finished and your redo list, mixed together, with blank stubs and their checks. `--phase 1` works before anything is ticked. |
| `python tools/run_checks.py --kind solutions --phase 8` | Checks that a phase's reference solutions pass their own checks — run it once when you install a new phase's packages. |
| `python tools/check_prereqs.py` | Checks the course order: nothing in a lesson or answer key uses a concept before the module that teaches it. Run it after editing course content. |

## 8. Progress signals

| Signal | What it means |
|---|---|
| You write the plan comments faster than the code | The thinking skill is forming — this is the goal |
| You solve a redo problem cleanly on the second attempt | Recall is sticking |
| You fail a checkpoint | Normal. Spend a week on `redo.md`, then retry |
| You can predict what agent-written code does before running it | Phases 4–5 have landed |
