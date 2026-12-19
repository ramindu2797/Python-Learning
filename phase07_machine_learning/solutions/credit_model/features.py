"""Turn raw applicant columns into model features (same code for training and serving)."""
import numpy as np
import pandas as pd

from .schema import CATEGORIES, FEATURES


def prepare(df: pd.DataFrame) -> pd.DataFrame:
    """Select input columns, fix categorical dtypes, and add engineered ratios."""
    X = df[FEATURES].copy()
    numeric = [c for c in FEATURES if c not in CATEGORIES]
    # A single applicant with a missing value gives an all-None column of dtype object; models need floats.
    X[numeric] = X[numeric].astype(float)
    for col, cats in CATEGORIES.items():
        X[col] = pd.Categorical(X[col], categories=cats)
    X["loan_to_income"] = X["loan_amount"] / X["monthly_income"]
    r = X["interest_rate"] / 12
    payment = X["loan_amount"] * r / (1 - (1 + r) ** -X["term_months"].astype(float))
    X["payment_to_income"] = payment / X["monthly_income"]
    X["employment_missing"] = X["employment_years"].isna().astype(int)
    return X.replace([np.inf, -np.inf], np.nan)
