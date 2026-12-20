# Course datasets

All data here is **synthetic** — generated for this course with fixed random seeds. Names of shops and places are used only to make the data feel familiar; all amounts, companies and people are invented.

In every notebook, the first cell defines `DATA`, the path to this folder, so you can write `DATA / "transactions.csv"` from anywhere in the course.

| File | Rows | Used in | Description |
|---|---|---|---|
| `transactions.json` / `.csv` | ~350 | Phases 1, 3, 6 | Personal card transactions, Jan–Jun 2026: `date`, `merchant`, `category`, `amount` (LKR) |
| `bank_exports/statement_2026_MM.csv` | 6 files | Phase 3 checkpoint | Messy bank statements: quoted amounts with commas, mixed date formats, blank rows, unparseable rows |
| `rules.json` | — | Phase 3 | Keyword → category rules for categorising bank descriptions |
| `customers_a.json`, `customers_b.json` | 30 + 25 | Phase 3 | Two overlapping customer lists with conflicting fields (merge exercise) |
| `sample_text.txt` | — | Phases 1, 3 | A short original passage for text-processing problems |
| `credit_default.csv` | 6,000 | Phases 6–8 | Loan applicants with a `default` target (~14% positive), missing values, categorical features |
| `property_prices.csv` | 3,000 | Phases 6–7 | Property listings with `price_lkr` target, for regression |
| `daily_sales.csv` | 1,096 | Phases 6–8 | Daily units sold 2023–2025 with trend, weekly and yearly seasonality, and promotions |
| `company_financials.csv` | 40 | Phases 6, 9 | Four years of income-statement and balance-sheet lines for 10 fictional companies |
| `docs/` | 8 docs | Phase 9 | Policy documents of a fictional lender, *Kelani Credit*, for retrieval (RAG) exercises |
| `statements/statement_2026_03.{png,pdf,json}` | 1 statement | Phase 9 (9.20 ★) | A synthetic one-page bank statement as an image and a PDF, plus its true values as JSON |
| `scaling_runs.csv` | 12 rows | Phase 8 (8.14 ★) | Synthetic training runs: model size and final loss, generated from the power law L = 26·N^-0.15 with 1% noise |

### `credit_default.csv` columns

`applicant_id`, `age`, `monthly_income` (LKR), `employment_years`, `credit_history_months`, `home_ownership`, `loan_purpose`, `region`, `loan_amount` (LKR), `term_months`, `interest_rate` (0–1), `debt_to_income` (0–1), `num_late_payments`, `default` (1 = defaulted).
