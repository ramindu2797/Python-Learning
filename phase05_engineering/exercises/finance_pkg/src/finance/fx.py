"""Currency conversion using a (pretend) exchange-rate API."""
import httpx

RATES_URL = "https://api.example.com/rates"


def fetch_rate(currency: str, client: httpx.Client | None = None) -> float:
    """Fetch today's LKR rate for `currency` from the rates API.

    Raises ValueError if the API doesn't know the currency.
    """
    client = client or httpx.Client(timeout=10)
    response = client.get(RATES_URL, params={"base": currency.upper(), "quote": "LKR"})
    response.raise_for_status()
    data = response.json()
    if "rate" not in data:
        raise ValueError(f"no rate for {currency}")
    return float(data["rate"])


def convert(amount: float, currency: str, client: httpx.Client | None = None) -> float:
    """Convert `amount` of `currency` to LKR, rounded to 2 decimals. LKR converts to itself."""
    if currency.upper() == "LKR":
        return round(amount, 2)
    return round(amount * fetch_rate(currency, client), 2)
