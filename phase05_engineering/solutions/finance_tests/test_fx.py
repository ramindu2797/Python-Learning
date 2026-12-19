"""Reference tests for finance.fx - the HTTP call is replaced by a fake client."""
import httpx
import pytest

from finance.fx import convert, fetch_rate


class FakeResponse:
    def __init__(self, payload, status=200):
        self._payload = payload
        self.status_code = status

    def json(self):
        return self._payload

    def raise_for_status(self):
        if self.status_code >= 400:
            raise httpx.HTTPStatusError("boom", request=None, response=None)


class FakeClient:
    """Records calls and returns canned responses - no network involved."""

    def __init__(self, payload, status=200):
        self.payload = payload
        self.status = status
        self.calls = []

    def get(self, url, params=None):
        self.calls.append((url, params))
        return FakeResponse(self.payload, self.status)


def test_fetch_rate_parses_the_response():
    client = FakeClient({"rate": "300.25"})
    assert fetch_rate("usd", client) == 300.25
    assert client.calls[0][1] == {"base": "USD", "quote": "LKR"}


def test_fetch_rate_unknown_currency():
    with pytest.raises(ValueError):
        fetch_rate("XYZ", FakeClient({"error": "unknown"}))


def test_fetch_rate_http_error_propagates():
    with pytest.raises(httpx.HTTPStatusError):
        fetch_rate("USD", FakeClient({}, status=503))


def test_convert_uses_rate():
    assert convert(10, "USD", FakeClient({"rate": 300.25})) == 3002.5


def test_convert_lkr_needs_no_api_call():
    client = FakeClient({"rate": 999})
    assert convert(1234.567, "lkr", client) == 1234.57
    assert client.calls == []


def test_convert_with_monkeypatch(monkeypatch):
    """Alternative style: replace fetch_rate itself inside the module."""
    import finance.fx as fx
    monkeypatch.setattr(fx, "fetch_rate", lambda currency, client=None: 2.0)
    assert fx.convert(50, "EUR") == 100.0
