"""Load named SQL statements and run each unit on a fresh synthetic database."""

import re
import sqlite3
from contextlib import closing
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SQL_DIR = ROOT / "sql"
UNITS = {path.name[:2]: path for path in sorted(SQL_DIR.glob("[0-9][0-9]_*.sql"))
         if not path.name.startswith("00_")}


def open_practice_db(database=":memory:"):
    if sqlite3.sqlite_version_info < (3, 25, 0):
        raise RuntimeError("SQLite 3.25+ is required for window functions")
    conn = sqlite3.connect(database, isolation_level=None)
    try:
        conn.execute("PRAGMA foreign_keys = ON")
        conn.executescript((SQL_DIR / "00_schema.sql").read_text(encoding="utf-8"))
        conn.executescript((SQL_DIR / "00_seed.sql").read_text(encoding="utf-8"))
    except Exception:
        conn.close()
        raise
    return conn


def named_statements(text):
    """Parse this project's '-- name: label' format, one statement per label.

    This is a small lesson-file loader, not a general-purpose SQL parser.
    sqlite3.execute also rejects multiple statements under a single label.
    """
    blocks = []
    name = None
    lines = []
    for line in text.splitlines():
        match = re.fullmatch(r"-- name: ([a-z][a-z0-9_]*)\s*", line)
        if match:
            if name is not None:
                blocks.append((name, "\n".join(lines).strip()))
            name, lines = match.group(1), []
        elif name is not None:
            lines.append(line)
        elif line.strip() and not line.lstrip().startswith("--"):
            raise ValueError("Every executable statement needs a -- name: label")
    if name is not None:
        blocks.append((name, "\n".join(lines).strip()))
    if not blocks:
        raise ValueError("No named SQL statements found")
    names = [name for name, _ in blocks]
    if len(names) != len(set(names)):
        raise ValueError("Statement names must be unique within a unit")
    for name, statement in blocks:
        if not sqlite3.complete_statement(statement):
            raise ValueError(f"Incomplete statement: {name}; include the final semicolon")
    return blocks


def execute_unit(conn, path):
    results = []
    for name, statement in named_statements(Path(path).read_text(encoding="utf-8")):
        try:
            cursor = conn.execute(statement)
            columns = [column[0] for column in cursor.description] if cursor.description else []
            rows = [list(row) for row in cursor.fetchall()] if columns else []
            results.append({"name": name, "columns": columns, "rows": rows,
                            "affected_rows": cursor.rowcount if cursor.rowcount >= 0 else None})
        except sqlite3.Error as error:
            if conn.in_transaction:
                conn.rollback()
            raise RuntimeError(f"{Path(path).name} / {name}: {error}") from error
    if conn.in_transaction:
        conn.rollback()
        raise RuntimeError(f"{Path(path).name} left a transaction open; changes rolled back")
    return results


def run_units(unit_ids):
    results = {}
    for unit_id in unit_ids:
        with closing(open_practice_db()) as conn:
            results[unit_id] = execute_unit(conn, UNITS[unit_id])
    return results


def build_database(path):
    """Create a standalone practice database; never replace an existing file."""
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("xb"):
        pass
    try:
        with closing(open_practice_db(str(target))):
            pass
    except Exception:
        target.unlink()  # This function created the file exclusively above.
        raise
    return target
