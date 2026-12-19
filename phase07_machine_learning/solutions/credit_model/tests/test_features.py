import numpy as np
import pandas as pd
import pytest
from pydantic import ValidationError

from credit_model.features import prepare
from credit_model.schema import Applicant

ROW = {"age": 40, "monthly_income": 200000.0, "employment_years": None, "credit_history_months": 120,
       "home_ownership": "rent", "loan_purpose": "vehicle", "region": "Western", "loan_amount": 1200000.0,
       "term_months": 36, "interest_rate": 0.12, "debt_to_income": 0.3, "num_late_payments": 0}


def test_prepare_adds_ratios_and_flags():
    X = prepare(pd.DataFrame([ROW]))
    assert X.loc[0, "loan_to_income"] == pytest.approx(6.0)
    assert X.loc[0, "employment_missing"] == 1
    r = 0.01
    expected_payment = 1_200_000 * r / (1 - (1 + r) ** -36)
    assert X.loc[0, "payment_to_income"] == pytest.approx(expected_payment / 200000)


def test_prepare_fixes_categories_even_for_unseen_mixes():
    X = prepare(pd.DataFrame([ROW]))
    assert list(X["region"].cat.categories)[0] == "Western"
    assert len(X["loan_purpose"].cat.categories) == 6


def test_missing_income_gives_nan_ratios_not_inf():
    X = prepare(pd.DataFrame([{**ROW, "monthly_income": None}]))
    assert np.isnan(X.loc[0, "loan_to_income"])


@pytest.mark.parametrize("bad", [{"age": 10}, {"term_months": 30}, {"region": "Mars"}, {"unexpected": 1}])
def test_schema_rejects_bad_input(bad):
    with pytest.raises(ValidationError):
        Applicant.model_validate({**ROW, **bad})


def test_single_row_with_missing_values_is_numeric():
    X = prepare(pd.DataFrame([{**ROW, "debt_to_income": None}]))
    assert X["debt_to_income"].dtype == float
