import pytest

from analyst_agent.tools import REGISTRY, TOOLS, compute_ratio, get_financials, list_companies, search_policies


def test_ten_companies():
    assert len(list_companies()) == 10


def test_get_financials_case_insensitive():
    assert get_financials("sigiri software", 2024) == get_financials("Sigiri Software", 2024)


def test_unknown_company_lists_valid_ones():
    with pytest.raises(ValueError, match="valid companies"):
        get_financials("Acme", 2024)


def test_current_ratio_matches_definition():
    f = get_financials("Lotus Apparel", 2023)
    assert compute_ratio("Lotus Apparel", 2023, "current_ratio") == round(f["current_assets"] / f["current_liabilities"], 4)


def test_search_finds_fees_doc():
    assert search_policies("early settlement fee")[0]["source"] == "03_fees_and_charges.md"


def test_every_tool_has_a_schema():
    assert {t["name"] for t in TOOLS} == set(REGISTRY)
