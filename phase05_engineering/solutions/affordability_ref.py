"""Reference implementation for the TDD exercise (src/finance/affordability.py)."""


def max_loan(monthly_income: float, existing_repayments: float, annual_rate: float, years: int,
             max_ratio: float = 0.4) -> float:
    """Largest principal whose repayment keeps total repayments <= max_ratio * income.

    Returns 0.0 if existing repayments already use up the allowance. Rounded down to 2 decimals.
    Raises ValueError for non-positive income or years, or a negative rate.
    """
    if monthly_income <= 0 or years <= 0 or annual_rate < 0:
        raise ValueError("income and years must be positive; rate cannot be negative")
    headroom = max_ratio * monthly_income - existing_repayments
    if headroom <= 0:
        return 0.0
    n = years * 12
    r = annual_rate / 12
    principal = headroom * n if r == 0 else headroom * (1 - (1 + r) ** -n) / r
    return int(principal * 100) / 100
