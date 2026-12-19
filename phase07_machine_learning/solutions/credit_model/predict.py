"""Serve predictions: validated input -> probability, decision and reason codes."""
import json
from functools import lru_cache
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import shap

from .features import prepare
from .schema import Applicant

REASONS = {
    "num_late_payments": "Recent late payments on existing credit",
    "debt_to_income": "High debt relative to income",
    "payment_to_income": "Repayment would be large relative to income",
    "loan_to_income": "Loan is large relative to income",
    "interest_rate": "Risk-based pricing indicates elevated risk",
    "monthly_income": "Income level",
    "employment_years": "Short employment history",
    "employment_missing": "Employment history not provided",
    "credit_history_months": "Limited credit history",
    "loan_amount": "Requested loan amount is large",
    "term_months": "Long loan term",
    "loan_purpose": "Loan purpose carries higher risk",
    "home_ownership": "Housing situation",
    "age": "Applicant age profile",
    "region": "Regional risk profile",
}


@lru_cache(maxsize=4)
def _load(artifacts_dir: str):
    folder = Path(artifacts_dir)
    model = joblib.load(folder / "model.joblib")
    meta = json.loads((folder / "metadata.json").read_text(encoding="utf-8"))
    return model, meta, shap.TreeExplainer(model)


def _frame(applicant: dict) -> pd.DataFrame:
    a = Applicant.model_validate(applicant)            # raises ValidationError on bad input
    return prepare(pd.DataFrame([a.model_dump()]))


def predict_pd(applicant: dict, artifacts_dir) -> float:
    model, _, _ = _load(str(artifacts_dir))
    return float(model.predict_proba(_frame(applicant))[:, 1][0])


def decide(applicant: dict, artifacts_dir, n_reasons: int = 3) -> dict:
    model, meta, explainer = _load(str(artifacts_dir))
    X = _frame(applicant)
    pd_ = float(model.predict_proba(X)[:, 1][0])
    threshold = meta["metrics"]["threshold"]
    decision = "decline" if pd_ >= threshold else "approve"
    reasons = []
    if decision == "decline":
        sv = np.asarray(explainer.shap_values(X))
        sv = sv[-1] if sv.ndim == 3 else sv          # some SHAP versions return one array per class
        row = sv[0]
        order = np.argsort(-row)
        reasons = [REASONS.get(X.columns[i], X.columns[i]) for i in order[:n_reasons] if row[i] > 0]
    return {"pd": round(pd_, 4), "decision": decision, "threshold": threshold, "reasons": reasons}
