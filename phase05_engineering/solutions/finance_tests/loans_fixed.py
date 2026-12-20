"""The fixed finance/loans.py - the only change is the loop range in amortisation_schedule."""


def monthly_payment(principal: float, annual_rate: float, years: int) -> float:
    """Amortised monthly payment, rounded to 2 decimals.

    Raises ValueError for a non-positive principal or term, or a negative rate.
    """
    if principal <= 0:
        raise ValueError("principal must be positive")
    if years <= 0:
        raise ValueError("years must be positive")
    if annual_rate < 0:
        raise ValueError("annual_rate cannot be negative")
    n = years * 12
    r = annual_rate / 12
    if r == 0:
        return round(principal / n, 2)
    return round(principal * r / (1 - (1 + r) ** -n), 2)


def total_interest(principal: float, annual_rate: float, years: int) -> float:
    """Total interest paid over the life of the loan, rounded to 2 decimals."""
    return round(monthly_payment(principal, annual_rate, years) * years * 12 - principal, 2)


def amortisation_schedule(principal: float, annual_rate: float, years: int) -> list[dict]:
    """One dict per month: month, payment, interest, principal_paid, balance.

    The final payment is adjusted so the balance ends at exactly 0.
    """
    payment = monthly_payment(principal, annual_rate, years)
    r = annual_rate / 12
    balance = principal
    rows = []
    for month in range(1, years * 12 + 1):          # FIX: was range(1, years * 12) - one month short
        interest = round(balance * r, 2)
        principal_paid = round(payment - interest, 2)
        if month == years * 12:
            principal_paid = round(balance, 2)
            payment = round(principal_paid + interest, 2)
        balance = round(balance - principal_paid, 2)
        rows.append({"month": month, "payment": payment, "interest": interest,
                     "principal_paid": principal_paid, "balance": balance})
    return rows
