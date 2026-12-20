"""Reference tests for finance.loans."""
import pytest

from finance.loans import amortisation_schedule, monthly_payment, total_interest


@pytest.mark.parametrize(
    "principal, rate, years, expected",
    [
        (1_000_000, 0.12, 5, 22244.45),
        (500_000, 0.10, 3, 16133.59),
        (120_000, 0.0, 1, 10000.0),          # zero-rate edge case
    ],
)
def test_monthly_payment_known_values(principal, rate, years, expected):
    assert monthly_payment(principal, rate, years) == pytest.approx(expected, abs=0.01)


@pytest.mark.parametrize("principal, rate, years", [(0, 0.1, 1), (-5, 0.1, 1), (1000, 0.1, 0), (1000, -0.01, 1)])
def test_monthly_payment_rejects_bad_input(principal, rate, years):
    with pytest.raises(ValueError):
        monthly_payment(principal, rate, years)


def test_total_interest_is_payments_minus_principal():
    assert total_interest(1_000_000, 0.12, 5) == pytest.approx(334_667.0, abs=0.01)


def test_total_interest_zero_rate():
    assert total_interest(120_000, 0.0, 1) == 0


@pytest.fixture
def schedule():
    return amortisation_schedule(1_000_000, 0.12, 5)


def test_schedule_has_one_row_per_month(schedule):
    assert len(schedule) == 60
    assert [row["month"] for row in schedule] == list(range(1, 61))


def test_schedule_ends_at_zero(schedule):
    assert schedule[-1]["balance"] == 0


def test_schedule_principal_sums_to_loan(schedule):
    assert sum(row["principal_paid"] for row in schedule) == pytest.approx(1_000_000, abs=0.05)


def test_schedule_rows_are_consistent(schedule):
    for row in schedule:
        assert row["payment"] == pytest.approx(row["interest"] + row["principal_paid"], abs=0.01)
