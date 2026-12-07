"""Run the SQL lessons without installing a database server or pip packages."""

import argparse
import json
import sqlite3
from pathlib import Path

from .runner import UNITS, build_database, run_units


def main(argv=None):
    parser = argparse.ArgumentParser(description="Run SQL practice against a fresh SQLite database")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--unit", choices=sorted(UNITS), help="Run one unit and print all its results")
    mode.add_argument("--all", action="store_true", help="Run all units (the default)")
    mode.add_argument("--build-db", type=Path, help="Create a new database file for a SQL editor")
    parser.add_argument("--export", type=Path, help="Write full query results as JSON")
    args = parser.parse_args(argv)
    if args.build_db and args.export:
        parser.error("--export is for unit execution, not --build-db")
    try:
        if args.build_db:
            print("Created:", build_database(args.build_db))
            return 0
        results = run_units([args.unit] if args.unit else sorted(UNITS))
        if args.export:
            # Exclusive creation protects existing results, source files and datasets.
            args.export.parent.mkdir(parents=True, exist_ok=True)
            with args.export.open("x", encoding="utf-8") as handle:
                json.dump(results, handle, ensure_ascii=False, indent=2, allow_nan=False)
                handle.write("\n")
        if args.unit:
            print(json.dumps(results[args.unit], ensure_ascii=False, indent=2))
        else:
            for unit_id, statements in results.items():
                selects = sum(bool(result["columns"]) for result in statements)
                print(f"Unit {unit_id}: {len(statements)} statements; {selects} result sets; OK")
        print("SQLite engine:", sqlite3.sqlite_version)
        if args.export:
            print("Full results:", args.export)
    except (ValueError, RuntimeError, OSError, sqlite3.Error) as error:
        parser.exit(1, f"Error: {error}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
