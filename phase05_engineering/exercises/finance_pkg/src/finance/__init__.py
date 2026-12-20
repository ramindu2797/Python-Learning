"""Small finance helpers used for testing practice."""
from finance.loans import amortisation_schedule, monthly_payment, total_interest
from finance.fx import convert, fetch_rate

__all__ = ["monthly_payment", "total_interest", "amortisation_schedule", "convert", "fetch_rate"]
