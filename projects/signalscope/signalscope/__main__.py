"""Command-line entry point: python -m signalscope --help."""

import argparse
import csv
import sqlite3
from contextlib import closing
from pathlib import Path

from .report import render_report
from .storage import analyse, import_measurements, read_measurements


def main(argv=None):
    parser = argparse.ArgumentParser(description="CSV → SQLite → Wi-Fi analytics dashboard")
    parser.add_argument("--input", type=Path, default=Path("data/demo_measurements.csv"))
    parser.add_argument("--db", type=Path, default=Path("output/measurements.sqlite"))
    parser.add_argument("--output", type=Path, default=Path("output/report.html"))
    parser.add_argument("--label", default="Synthetic demonstration data")
    args = parser.parse_args(argv)
    # Prevent an accidental output path from replacing the input or database.
    paths = [path.resolve() for path in (args.input, args.db, args.output)]
    if len(set(paths)) != 3:
        parser.error("input, db and output must use different paths")
    try:
        records = read_measurements(args.input)
        args.db.parent.mkdir(parents=True, exist_ok=True)
        with closing(sqlite3.connect(args.db)) as conn:
            inserted = import_measurements(conn, records)
            groups = analyse(conn)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(render_report(groups, args.label), encoding="utf-8")
    except (ValueError, OSError, sqlite3.Error, csv.Error) as error:
        parser.exit(1, f"Error: {error}\n")
    print(f"Imported {inserted} new measurements. Report: {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
