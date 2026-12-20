# Checkpoint 7 — A credit default model, end to end

**~5 sessions · no solutions, no AI completions** (library docs allowed). This is the first project that looks like real ML work: a small package that trains, evaluates, saves and serves a model — and explains its decisions.

## Build

Create a package folder **`phase07_machine_learning/workspace/credit_model/`** with at least:

| Module | Responsibility |
|---|---|
| `__init__.py` | package marker (a docstring is enough) |
| `schema.py` | a Pydantic `Applicant` model for the 12 raw input columns (forbid extra fields; `Literal`s for categories and term; optional income/employment/DTI) and a `FEATURES` list |
| `features.py` | `prepare(df) -> DataFrame` — the **same** feature code for training and serving: fixed categorical dtypes, engineered ratios (e.g. loan-to-income, payment-to-income), a missing-employment flag |
| `train.py` | `train(data_path, artifacts_dir, seed=0) -> dict` — split train/validation/test (stratified), fit a gradient-boosting model with early stopping on validation, choose the decline threshold that **maximises profit on validation** (margin 8% of the loan on goods, loss 60% on defaults), evaluate on test, and save `model.joblib`, `metadata.json` and `MODEL_CARD.md` into `artifacts_dir`. Return a metrics dict with at least `test_auc`, `test_brier`, `threshold`, plus `test_ece` (expected calibration error on test, 7.17) and `approval_rate_by_age_band` (`{"under_30": ..., "30_plus": ...}` on test at your threshold, 7.18). The model card must have **Calibration** and **Fairness** sections |
| `predict.py` | `predict_pd(applicant: dict, artifacts_dir) -> float` and `decide(applicant: dict, artifacts_dir) -> dict` returning `{"pd", "decision" ("approve"/"decline"), "threshold", "reasons"}` — `reasons` = up to 3 plain-language reason codes from SHAP for declines, `[]` for approvals. Invalid input must raise `pydantic.ValidationError` |
| `tests/` | pytest tests for `prepare` and the schema (at least 4 tests) |

Also:

- monotonic constraints so predicted risk never decreases with more late payments,
- the model card from 7.16 filled in from the actual metrics.

## Targets

- Test AUC ≥ 0.79 and Brier score ≤ 0.105 on a 20% stratified test split.
- The chosen threshold makes a profit on test where approving everyone loses money.

## Check

Run [`checkpoint7_check.ipynb`](checkpoint7_check.ipynb). Then explain your model to an imaginary risk committee in five sentences (write them at the bottom of `MODEL_CARD.md`).
