"""Expense report CLI.

Usage:
    python expense_report.py STATEMENTS_DIR --rules RULES_JSON --out SUMMARY_CSV [-v]
"""
import argparse
import logging
import sys
from pathlib import Path

from categorise import categorise, load_rules
from parsing import ParseError, parse_row, read_statement
from summary import summarise, write_summary

log = logging.getLogger("expense_report")


def build_parser():
    p = argparse.ArgumentParser(description="Summarise bank statement exports by month and category.")
    p.add_argument("statements_dir", help="folder containing statement_*.csv files")
    p.add_argument("--rules", required=True, help="JSON file of category -> keywords")
    p.add_argument("--out", required=True, help="where to write the summary CSV")
    p.add_argument("-v", "--verbose", action="store_true", help="show debug logging")
    return p


def load_transactions(folder: Path, rules: dict):
    transactions, skipped = [], 0
    for path in sorted(folder.glob("statement_*.csv")):
        for line_no, row in read_statement(path):
            try:
                tx = parse_row(row)
            except ParseError as e:
                skipped += 1
                log.warning("%s line %d: %s - skipped", path.name, line_no, e)
                continue
            tx["category"] = categorise(tx["description"], rules)
            transactions.append(tx)
        log.debug("read %s", path.name)
    return transactions, skipped


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    logging.basicConfig(level=logging.DEBUG if args.verbose else logging.INFO,
                        format="%(levelname)s %(message)s")
    folder = Path(args.statements_dir)
    if not folder.is_dir():
        log.error("%s is not a folder", folder)
        return 1
    rules = load_rules(Path(args.rules))
    transactions, skipped = load_transactions(folder, rules)
    rows = summarise(transactions)
    write_summary(rows, Path(args.out))
    log.info("processed %d transactions, skipped %d rows, wrote %s", len(transactions), skipped, args.out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
