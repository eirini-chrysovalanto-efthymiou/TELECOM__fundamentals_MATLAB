"""Validate CSV measurements and import them in one transaction."""

import csv
import math
import sqlite3
from datetime import datetime, timezone
from pathlib import Path

FIELDS = ("sample_id", "timestamp", "location", "band_ghz", "signal_dbm",
          "latency_ms", "download_mbps", "packet_loss_pct")
RESOURCES = Path(__file__).parent


def table_exists(conn, table):
    # Adapted from simonw/csvs-to-sqlite, utils.table_exists (Apache-2.0).
    # Changes: SQL single-quoted literal and a boolean return value.
    # See THIRD_PARTY.md and licenses/Apache-2.0.txt.
    return bool(conn.execute(
        "SELECT count(*) FROM sqlite_master WHERE type='table' AND name=?",
        [table],
    ).fetchone()[0])


def read_measurements(path):
    """Return validated rows; reject the whole input on the first bad row."""
    records = []
    seen = set()
    with Path(path).open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle, strict=True)
        if reader.fieldnames != list(FIELDS):
            raise ValueError("CSV columns must be: " + ",".join(FIELDS))
        for line, row in enumerate(reader, start=2):
            try:
                if None in row or any(value is None for value in row.values()):
                    raise ValueError("wrong number of fields")
                sample_id = row["sample_id"].strip()
                location = row["location"].strip()
                if not sample_id or not location or len(location) > 100:
                    raise ValueError("sample_id and location are required; location max 100 characters")
                if sample_id in seen:
                    raise ValueError("duplicate sample_id in CSV")
                timestamp = datetime.fromisoformat(row["timestamp"].replace("Z", "+00:00"))
                if timestamp.utcoffset() is None:
                    raise ValueError("timestamp requires a timezone offset")
                timestamp = timestamp.astimezone(timezone.utc).isoformat()
                numbers = [float(row[key]) for key in FIELDS[3:]]
                if not all(math.isfinite(value) for value in numbers):
                    raise ValueError("numeric values must be finite")
                band, signal, latency, download, loss = numbers
                if band not in (2.4, 5, 6):
                    raise ValueError("band_ghz must be 2.4, 5 or 6")
                if not (-130 <= signal <= 0 and latency >= 0 and download >= 0 and 0 <= loss <= 100):
                    raise ValueError("measurement outside permitted range")
                records.append((sample_id, timestamp, location, *numbers))
                seen.add(sample_id)
            except (ValueError, TypeError) as error:
                raise ValueError(f"CSV line {line}: {error}") from error
    if not records:
        raise ValueError("CSV has no measurements")
    return records


def import_measurements(conn, records):
    """Repeat imports are safe; changed IDs are rejected, never overwritten."""
    if not table_exists(conn, "measurements"):
        conn.executescript((RESOURCES / "schema.sql").read_text(encoding="utf-8"))
    inserted = 0
    with conn:
        for record in records:
            existing = conn.execute(
                "SELECT * FROM measurements WHERE sample_id = ?", (record[0],)
            ).fetchone()
            if existing is not None:
                if tuple(existing) != tuple(record):
                    raise ValueError(f"sample_id {record[0]!r} already has different data")
                continue
            conn.execute("INSERT INTO measurements VALUES (?, ?, ?, ?, ?, ?, ?, ?)", record)
            inserted += 1
    return inserted


def analyse(conn):
    """Return one group per location and band, with an explicit alert rule."""
    conn.row_factory = sqlite3.Row
    query = (RESOURCES / "analysis.sql").read_text(encoding="utf-8")
    return [dict(row) for row in conn.execute(query)]
