"""Run the actual lesson queries on a fresh MySQL 8.4 practice database.

No tables are dropped and an existing nonempty database is rejected.
Credentials come only from SQL_PRACTICE_* environment variables.
"""

import os
import re
import sqlite3
import sys
from datetime import date
from decimal import Decimal
from pathlib import Path

import mysql.connector

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from sql_practice.runner import UNITS, named_statements, run_units


def adapt_query(statement):
    statement = re.sub(r"strftime\('%Y-%m',\s*([^()]+)\)", r"DATE_FORMAT(\1, '%Y-%m')", statement)
    statement = statement.replace("ROLLBACK TO before_delete", "ROLLBACK TO SAVEPOINT before_delete")
    return statement.replace("RELEASE before_delete", "RELEASE SAVEPOINT before_delete")


def normalise(value):
    if isinstance(value, Decimal):
        return int(value) if value == value.to_integral_value() else float(value)
    if isinstance(value, date):
        return value.isoformat()
    return value


def execute_setup(cursor, path):
    pending = ""
    for line in path.read_text(encoding="utf-8").splitlines(keepends=True):
        pending += line
        if sqlite3.complete_statement(pending):
            cursor.execute(pending)
            pending = ""
    if pending.strip() and not all(not line.strip() or line.lstrip().startswith('--') for line in pending.splitlines()):
        raise ValueError(f"Incomplete setup file: {path.name}")


def main():
    database = os.environ.get("SQL_PRACTICE_DATABASE", "sql_practice_ci")
    if not database.startswith("sql_practice_"):
        raise ValueError("Use a dedicated database named sql_practice_...")
    conn = mysql.connector.connect(
        host=os.environ.get("SQL_PRACTICE_HOST", "127.0.0.1"),
        port=int(os.environ.get("SQL_PRACTICE_PORT", "3306")),
        user=os.environ.get("SQL_PRACTICE_USER", "root"),
        password=os.environ["SQL_PRACTICE_PASSWORD"], database=database, autocommit=True)
    try:
        cursor = conn.cursor(buffered=True)
        cursor.execute("SELECT VERSION()")
        print("MySQL engine:", cursor.fetchone()[0])
        cursor.execute("SELECT COUNT(*) FROM information_schema.tables WHERE table_schema=DATABASE()")
        if cursor.fetchone()[0] != 0:
            raise ValueError("The practice database must be empty; existing tables will not be replaced")
        execute_setup(cursor, ROOT / "mysql/schema.sql")
        execute_setup(cursor, ROOT / "sql/00_seed.sql")
        expected = run_units(sorted(UNITS))
        count = 0
        for unit_id, path in UNITS.items():
            for (name, statement), reference in zip(named_statements(path.read_text(encoding="utf-8")), expected[unit_id]):
                cursor.execute(adapt_query(statement))
                columns = list(cursor.column_names) if cursor.with_rows else []
                rows = [[normalise(value) for value in row] for row in cursor.fetchall()] if cursor.with_rows else []
                if columns != reference["columns"] or rows != reference["rows"]:
                    raise AssertionError(f"Unit {unit_id} / {name}: MySQL result differs: {columns}, {rows}")
                count += 1
            print(f"Unit {unit_id}: MySQL results match SQLite")
        cursor.execute("SELECT COUNT(*) FROM products")
        if cursor.fetchone()[0] != 5:
            raise AssertionError("CRUD did not restore the original products")
        print(f"All {count} SQL statements executed and checked on MySQL")
        cursor.close()
    finally:
        if conn.in_transaction:
            conn.rollback()
        conn.close()


if __name__ == "__main__":
    main()
