# Answer key — `exercises/review_me/agent_report.py`

Open only after you've done your own review in [`5.05_reading_reviewing_code_practice.ipynb`](../5.05_reading_reviewing_code/5.05_reading_reviewing_code_practice.ipynb).

| # | Line(s) | Problem | Why it matters | Fix |
|---|---|---|---|---|
| 1 | 11, 72 | **Hard-coded API key** | Anyone with repo access (or a leaked copy) can use it. Once committed, it must be rotated. | Read from `os.environ["REPORTING_API_KEY"]` (via `.env` locally). |
| 2 | 23–24 | **`except Exception: pass`** | A missing file, a bad number or a typo all silently produce an empty list → the report shows nothing and nobody knows why. | Catch specific errors per row, log them with the line number, and let a missing file raise. |
| 3 | 30 | **SQL built with an f-string** | A segment value like `x' OR '1'='1` changes the query (SQL injection). | `conn.execute("SELECT * FROM loans WHERE segment = ?", (segment,))` |
| 4 | 29–32 | **Connection never closed** | Leaks connections; with many calls the DB runs out. | `with sqlite3.connect(db_path) as conn:` (and close it), or `contextlib.closing`. |
| 5 | 37 | **Boundary: `> 90` vs "90+ days"** | Loans exactly 90 days past due are excluded, understating the NPL ratio. | `>= 90` — and a test for exactly 90. |
| 6 | 36 | **Docstring says percentage, code returns a fraction** | Consumers will be off by 100×. | Decide the unit, make code and docstring agree, name it (`npl_ratio` fraction or `npl_pct`). |
| 7 | 38 | **Division by zero** | An empty segment or zero total balance crashes the whole report. | Return `0.0` (or `None`) when the denominator is 0, and test it. |
| 8 | 41–44 | **Mutable default argument that's mutated** | `segments=[]` is shared between calls: the second call includes the first call's segments (and may divide by zero for segments with no loans). | `segments: list[str] | None = None`, create a new list inside — or just derive the segments with a set. |
| 9 | 41–61 | **Duplicated logic** | `npl_by_segment` and `npl_by_region` are the same function with a different key; bugs must be fixed twice. | One `npl_by(loans, key)` function. |
| 10 | 64–68 | **Dead code** | `format_old_report` is never used; it confuses readers. | Delete it. |
| 11 | 72–73 | **HTTP status not checked, no timeout set explicitly** | A 500 error page is treated as a successful response (`.json()` may also crash on HTML). | `response.raise_for_status()`; set an explicit `timeout=`; consider retries. |
| 12 | 84 | **A test that can't fail** | `assert ... is not None` passes for any number — including wrong ones. It gives false confidence. | Assert real values, include a 90-day boundary case and an empty-input case. |

Also worth mentioning (not scored): `main` prints instead of logging; `load_loans` doesn't pass `encoding="utf-8"`; single-letter `l` variables are easy to confuse with `1`; there's no type hinting; posting and computing are mixed in `main`, which makes testing harder.
