"""Parse rows from messy bank-statement CSV exports."""
import csv
from datetime import date, datetime
from pathlib import Path

DATE_FORMATS = ["%Y-%m-%d", "%d/%m/%Y", "%d %b %Y"]


class ParseError(Exception):
    """A statement row couldn't be parsed."""


def parse_date(text: str) -> date:
    for fmt in DATE_FORMATS:
        try:
            return datetime.strptime(text.strip(), fmt).date()
        except ValueError:
            continue
    raise ParseError(f"bad date {text!r}")


def parse_amount(text: str) -> float:
    cleaned = text.replace(",", "").strip()
    try:
        return float(cleaned)
    except ValueError:
        raise ParseError(f"bad amount {text!r}") from None


def read_statement(path: Path):
    """Yield (line_number, row_dict) for every non-blank data row."""
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        header = next(reader)
        for line_no, cells in enumerate(reader, start=2):
            if not any(c.strip() for c in cells):
                continue
            yield line_no, dict(zip(header, cells))


def parse_row(row: dict) -> dict:
    return {
        "date": parse_date(row["Txn Date"]),
        "description": row["Description"].strip(),
        "amount": parse_amount(row["Debit (LKR)"]),
    }
