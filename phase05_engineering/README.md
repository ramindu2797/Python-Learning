# Phase 5 — Engineering habits

**Weeks 27–30 · ~22 sessions**

The difference between code that works on your laptop and code a team can trust — and the phase that makes you a sharper **reviewer** of what your coding agent produces.

| # | Lesson | Practice | Sessions |
|---|---|---|---|
| 5.01 | [Project structure and dependencies](5.01_project_structure/5.01_project_structure_lesson.ipynb) | [practice](5.01_project_structure/5.01_project_structure_practice.ipynb) | 3 |
| 5.02 | [Testing with pytest](5.02_testing_pytest/5.02_testing_pytest_lesson.ipynb) | [practice](5.02_testing_pytest/5.02_testing_pytest_practice.ipynb) | 4 |
| 5.03 | [Code quality tools](5.03_code_quality/5.03_code_quality_lesson.ipynb) | [practice](5.03_code_quality/5.03_code_quality_practice.ipynb) | 1 |
| 5.04 | [Git for teams](5.04_git_for_teams/5.04_git_for_teams_lesson.ipynb) | exercises inside the lesson | 2 |
| 5.05 | [Reading and reviewing code you didn't write](5.05_reading_reviewing_code/5.05_reading_reviewing_code_lesson.ipynb) | [practice](5.05_reading_reviewing_code/5.05_reading_reviewing_code_practice.ipynb) | 3, then weekly |
| 5.06 | [CI and shipping code](5.06_ci_and_shipping/5.06_ci_and_shipping_lesson.ipynb) | [practice](5.06_ci_and_shipping/5.06_ci_and_shipping_practice.ipynb) | 3 |
| 5.07 | [Working with coding agents](5.07_working_with_coding_agents/5.07_working_with_coding_agents_lesson.ipynb) | [practice](5.07_working_with_coding_agents/5.07_working_with_coding_agents_practice.ipynb) | 3 |
| ✔ | [Checkpoint 5 — ship your expense tool properly](checkpoint/checkpoint5_ship_it.md) | | 3 |

Exercise material lives in [`exercises/`](exercises/):

- `finance_pkg/` — a small package with **no tests yet** (you'll write them in 5.02),
- `lint_me/` — code that works but needs cleaning (5.03),
- `review_me/` — an "agent-written" module with planted problems (5.05).

## Done when

Your Checkpoint 3 expense tool is an installable package with tests for every public function, clean lint and type-check output, a README, and a pull request you reviewed against the checklist in 5.05.
