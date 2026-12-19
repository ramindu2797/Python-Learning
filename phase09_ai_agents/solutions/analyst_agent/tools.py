"""The agent's tools: plain, tested functions plus their JSON schemas."""
import re
from functools import lru_cache

import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer

from .config import DATA

RATIOS = {
    "gross_margin": ("revenue - cost_of_sales", "revenue"),
    "net_margin": ("net_income", "revenue"),
    "current_ratio": ("current_assets", "current_liabilities"),
    "debt_to_assets": ("total_liabilities", "total_assets"),
    "interest_cover": ("revenue - cost_of_sales - operating_expenses", "interest_expense"),
}


@lru_cache(maxsize=1)
def _financials() -> pd.DataFrame:
    return pd.read_csv(DATA / "company_financials.csv")


def list_companies() -> list[str]:
    """List the client companies we hold financial statements for."""
    return sorted(_financials()["company"].unique())


def _row(company: str, year: int) -> pd.Series:
    fin = _financials()
    match = fin[fin["company"].str.lower() == str(company).strip().lower()]
    if match.empty:
        raise ValueError(f"unknown company {company!r}; valid companies: {list_companies()}")
    row = match[match["year"] == int(year)]
    if row.empty:
        raise ValueError(f"no {year} data for {company}; available years: {sorted(match['year'].tolist())}")
    return row.iloc[0]


def get_financials(company: str, year: int) -> dict:
    """Get one company's financial statement figures (LKR) for one year."""
    row = _row(company, year)
    return {k: float(v) for k, v in row.drop(["company", "year"]).items()}


def compute_ratio(company: str, year: int, ratio: str) -> float:
    """Compute a financial ratio for a company and year: gross_margin, net_margin, current_ratio, debt_to_assets or interest_cover."""
    if ratio not in RATIOS:
        raise ValueError(f"unknown ratio {ratio!r}; valid ratios: {sorted(RATIOS)}")
    values = get_financials(company, year)
    numerator, denominator = (pd.eval(expr, local_dict=values) for expr in RATIOS[ratio])
    return round(float(numerator) / float(denominator), 4)


@lru_cache(maxsize=1)
def _policy_index():
    sections = []
    for path in sorted((DATA / "docs").glob("*.md")):
        text = path.read_text(encoding="utf-8")
        title = next((l[2:].strip() for l in text.splitlines() if l.startswith("# ")), path.stem)
        for block in re.split(r"(?m)^## ", text)[1:]:
            heading, _, body = block.partition("\n")
            sections.append({"source": path.name, "section": heading.strip(),
                             "text": f"{title} > {heading.strip()}\n{body.strip()}"})
    vectorizer = TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True, stop_words="english")
    matrix = vectorizer.fit_transform([s["text"] for s in sections])
    return sections, vectorizer, matrix


def search_policies(query: str, k: int = 3) -> list[dict]:
    """Search Kelani Credit's lending policy documents; returns the best-matching sections with their source file."""
    sections, vectorizer, matrix = _policy_index()
    scores = (matrix @ vectorizer.transform([query]).T).toarray().ravel()
    top = np.argsort(-scores)[:k]
    return [{**sections[i], "text": sections[i]["text"][:700], "score": round(float(scores[i]), 3)}
            for i in top if scores[i] > 0]


def _schema(properties: dict, required: list[str]) -> dict:
    return {"type": "object", "properties": properties, "required": required}


TOOLS = [
    {"name": "list_companies", "description": list_companies.__doc__, "input_schema": _schema({}, [])},
    {"name": "get_financials", "description": get_financials.__doc__,
     "input_schema": _schema({"company": {"type": "string"}, "year": {"type": "integer"}}, ["company", "year"])},
    {"name": "compute_ratio", "description": compute_ratio.__doc__,
     "input_schema": _schema({"company": {"type": "string"}, "year": {"type": "integer"},
                              "ratio": {"type": "string", "enum": sorted(RATIOS)}}, ["company", "year", "ratio"])},
    {"name": "search_policies", "description": search_policies.__doc__,
     "input_schema": _schema({"query": {"type": "string"}, "k": {"type": "integer", "minimum": 1, "maximum": 5}}, ["query"])},
]

REGISTRY = {"list_companies": list_companies, "get_financials": get_financials,
            "compute_ratio": compute_ratio, "search_policies": search_policies}
