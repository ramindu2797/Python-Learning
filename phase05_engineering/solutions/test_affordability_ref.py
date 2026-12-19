import pytest

from finance.affordability import max_loan
from finance.loans import monthly_payment


def test_zero_rate():
    assert max_loan(100_000, 0, 0.0, 1) == pytest.approx(480_000)


def test_payment_on_max_loan_fits_the_ratio():
    principal = max_loan(250_000, 20_000, 0.12, 5)
    assert monthly_payment(principal, 0.12, 5) + 20_000 <= 0.4 * 250_000 + 0.01


def test_no_headroom_returns_zero():
    assert max_loan(100_000, 45_000, 0.1, 5) == 0.0


def test_custom_ratio():
    assert max_loan(100_000, 0, 0.0, 1, max_ratio=0.5) == pytest.approx(600_000)


@pytest.mark.parametrize("args", [(0, 0, 0.1, 5), (100_000, 0, -0.1, 5), (100_000, 0, 0.1, 0)])
def test_bad_input(args):
    with pytest.raises(ValueError):
        max_loan(*args)
