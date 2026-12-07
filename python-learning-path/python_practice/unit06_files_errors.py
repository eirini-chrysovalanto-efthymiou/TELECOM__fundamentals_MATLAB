"""06 · pathlib, CSV/JSON, context managers and exception handling."""

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read_csv_rows(path):
    """Read text fields as dictionaries; numeric conversion happens later."""
    with Path(path).open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def write_json(path, data):
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False) + "\n",
                      encoding="utf-8")


def parse_quantity(text):
    """Convert integer text to a nonnegative quantity, with a clear error."""
    try:
        quantity = int(text)
    except (ValueError, TypeError) as error:
        raise ValueError("Quantity must be an integer") from error
    if quantity < 0:
        raise ValueError("Quantity cannot be negative")
    return quantity


def main():
    rows = read_csv_rows(ROOT / "data/orders.csv")
    target = ROOT / "output/csv_preview.json"
    write_json(target, rows[:2])
    print(f"Read {len(rows)} raw records; preview saved to {target}")
    for text in ["2", "", "-1"]:
        try:
            print(repr(text), "->", parse_quantity(text))
        except ValueError as error:
            print(repr(text), "->", error)


if __name__ == "__main__":
    main()
