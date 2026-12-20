"""Input schema: the single source of truth for features and allowed values."""
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

HOME = ["rent", "mortgage", "own", "family"]
PURPOSE = ["vehicle", "education", "home_improvement", "business", "personal", "debt_consolidation"]
REGION = ["Western", "Central", "Southern", "Northern", "Eastern", "North Western"]
CATEGORIES = {"home_ownership": HOME, "loan_purpose": PURPOSE, "region": REGION}


class Applicant(BaseModel):
    model_config = ConfigDict(extra="forbid")

    age: int = Field(ge=18, le=100)
    monthly_income: float | None = Field(default=None, gt=0)
    employment_years: float | None = Field(default=None, ge=0)
    credit_history_months: float = Field(ge=0)
    home_ownership: Literal["rent", "mortgage", "own", "family"]
    loan_purpose: Literal["vehicle", "education", "home_improvement", "business", "personal", "debt_consolidation"]
    region: Literal["Western", "Central", "Southern", "Northern", "Eastern", "North Western"]
    loan_amount: float = Field(gt=0)
    term_months: Literal[12, 24, 36, 48, 60]
    interest_rate: float = Field(gt=0, lt=1)
    debt_to_income: float | None = Field(default=None, ge=0, le=5)
    num_late_payments: int = Field(ge=0)


FEATURES = list(Applicant.model_fields)
