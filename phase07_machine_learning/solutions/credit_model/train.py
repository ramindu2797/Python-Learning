"""Train, evaluate, choose a threshold, and save the model with metadata and a model card."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

import joblib
import lightgbm as lgb
import numpy as np
import pandas as pd
import sklearn
from sklearn.calibration import calibration_curve
from sklearn.metrics import brier_score_loss, roc_auc_score
from sklearn.model_selection import train_test_split

from .features import prepare

MARGIN, LGD = 0.08, 0.60
MONOTONE = {"num_late_payments": 1, "debt_to_income": 0, "interest_rate": 1}


def profit(y, p, loans, threshold):
    approve = p < threshold
    return float((MARGIN * loans * (approve & (y == 0))).sum() - (LGD * loans * (approve & (y == 1))).sum())


def train(data_path, artifacts_dir, seed: int = 0) -> dict:
    df = pd.read_csv(data_path)
    y = df["default"].to_numpy()
    X = prepare(df)
    X_trval, X_test, y_trval, y_test = train_test_split(X, y, test_size=0.2, stratify=y, random_state=seed)
    X_tr, X_val, y_tr, y_val = train_test_split(X_trval, y_trval, test_size=0.25, stratify=y_trval, random_state=seed)

    constraints = [MONOTONE.get(c, 0) for c in X.columns]
    model = lgb.LGBMClassifier(n_estimators=3000, learning_rate=0.03, num_leaves=15, min_child_samples=40,
                               subsample=0.8, subsample_freq=1, colsample_bytree=0.8, reg_lambda=1.0,
                               monotone_constraints=constraints, random_state=seed, verbose=-1)
    model.fit(X_tr, y_tr, eval_set=[(X_val, y_val)], eval_metric="auc",
              callbacks=[lgb.early_stopping(100, verbose=False)])

    p_val = model.predict_proba(X_val)[:, 1]
    grid = np.linspace(0.02, 0.6, 59)
    threshold = float(grid[int(np.argmax([profit(y_val, p_val, X_val["loan_amount"].to_numpy(), t) for t in grid]))])

    p_test = model.predict_proba(X_test)[:, 1]
    observed, predicted = calibration_curve(y_test, p_test, n_bins=10, strategy="quantile")
    ece = float(np.mean(np.abs(observed - predicted)))  # equal-count bins, so the plain mean is the weighted ECE
    approve = p_test < threshold
    age = df.loc[X_test.index, "age"].to_numpy()
    bands = {"under_30": round(float(approve[age < 30].mean()), 4),
             "30_plus": round(float(approve[age >= 30].mean()), 4)}
    metrics = {
        "test_auc": round(float(roc_auc_score(y_test, p_test)), 4),
        "test_brier": round(float(brier_score_loss(y_test, p_test)), 4),
        "test_ece": round(ece, 4),
        "approval_rate_by_age_band": bands,
        "disparate_impact_age": round(min(bands.values()) / max(bands.values()), 4),
        "threshold": round(threshold, 3),
        "best_iteration": int(model.best_iteration_),
        "test_profit_model": round(profit(y_test, p_test, X_test["loan_amount"].to_numpy(), threshold)),
        "test_profit_approve_all": round(profit(y_test, p_test, X_test["loan_amount"].to_numpy(), 1.01)),
    }

    out = Path(artifacts_dir)
    out.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, out / "model.joblib")
    meta = {
        "model_name": "credit_pd", "version": "1.0.0",
        "trained_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "training_data_sha256": hashlib.sha256(Path(data_path).read_bytes()).hexdigest(),
        "features": list(X.columns), "metrics": metrics,
        "library_versions": {"scikit-learn": sklearn.__version__, "lightgbm": lgb.__version__,
                             "pandas": pd.__version__, "numpy": np.__version__},
    }
    (out / "metadata.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
    (out / "MODEL_CARD.md").write_text(model_card(metrics), encoding="utf-8")
    return metrics


def model_card(m: dict) -> str:
    return f"""# Model card - credit_pd v1.0.0

**Intended use:** rank loan applications by probability of default at application time and support an
approve/decline decision with a profit-based threshold ({m['threshold']}). Not for pricing individual loans,
for existing-customer behavioural scoring, or for any population unlike the training data.

**Data:** synthetic `credit_default.csv` (6,000 applications, ~14% default). Split 60/20/20 train/validation/test.

**Model:** LightGBM, early-stopped on validation AUC ({m['best_iteration']} trees), monotonic in
late payments and interest rate.

**Performance (test):** AUC {m['test_auc']}, Brier {m['test_brier']}.
Profit at the chosen threshold: {m['test_profit_model']:,} LKR vs {m['test_profit_approve_all']:,} LKR approving everyone.

**Calibration (test):** Brier {m['test_brier']}, expected calibration error {m['test_ece']} (10 equal-count bins).

**Fairness (test, approvals at the chosen threshold, by age band):** under 30:
{m['approval_rate_by_age_band']['under_30']:.1%}, 30 and over: {m['approval_rate_by_age_band']['30_plus']:.1%};
disparate-impact ratio {m['disparate_impact_age']} (review if below 0.8). Age is not a model input, but income,
employment and credit history correlate with it, so outcomes are monitored by age band.

**Limitations:** synthetic data; no macroeconomic features; threshold assumes 8% margin and 60% LGD.

**Monitoring:** monthly PSI on the score and on each input (investigate > 0.25); quarterly AUC/calibration
review once outcomes mature.

**Owner:** <your name>
"""
