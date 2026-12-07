#!/usr/bin/env python3
"""SignalScope — a small, reproducible Wi-Fi quality pipeline.

Generates 72 synthetic Wi-Fi measurements (36 per band), validates them,
loads them into SQLite, and reports download speed and latency per
frequency band with plain SQL. Pure standard library.

    python3 signalscope_pipeline.py

The data are synthetic; the figures demonstrate the workflow, not a real network.
"""
from __future__ import annotations
import random, sqlite3, statistics
from dataclasses import dataclass

RANDOM_SEED = 42
SAMPLES_PER_BAND = 36
# band -> (download mean/sd Mbps, latency mean/sd ms)
BANDS = {"2.4 GHz": (99.4, 10.0, 28.6, 4.0), "5 GHz": (147.0, 12.0, 15.3, 3.0)}


@dataclass(frozen=True)
class Sample:
    band: str
    download_mbps: float
    latency_ms: float


def generate() -> list[Sample]:
    rng = random.Random(RANDOM_SEED)
    rows: list[Sample] = []
    for band, (d_mean, d_sd, l_mean, l_sd) in BANDS.items():
        for _ in range(SAMPLES_PER_BAND):
            rows.append(Sample(
                band,
                round(max(1.0, rng.gauss(d_mean, d_sd)), 1),
                round(max(1.0, rng.gauss(l_mean, l_sd)), 1),
            ))
    return rows


def validate(rows: list[Sample]) -> list[Sample]:
    """Drop rows with an unknown band or out-of-range readings."""
    return [r for r in rows
            if r.band in BANDS and 0 < r.download_mbps < 2000 and 0 < r.latency_ms < 1000]


def load(rows: list[Sample]) -> sqlite3.Connection:
    con = sqlite3.connect(":memory:")
    con.execute("CREATE TABLE sample("
                "band TEXT NOT NULL, download_mbps REAL NOT NULL, latency_ms REAL NOT NULL)")
    con.executemany("INSERT INTO sample VALUES (?,?,?)",
                    [(r.band, r.download_mbps, r.latency_ms) for r in rows])
    con.commit()
    return con


SUMMARY_SQL = """
SELECT band,
       COUNT(*)                     AS samples,
       ROUND(AVG(download_mbps), 1) AS avg_download
FROM sample
GROUP BY band
ORDER BY band;
"""


def main() -> None:
    rows = validate(generate())
    con = load(rows)
    print(f"Validated {len(rows)} samples\n")
    print(f"{'band':8} {'n':>3} {'avg download':>13} {'median latency':>16}")
    for band, n, avg_dl in con.execute(SUMMARY_SQL):
        med_lat = statistics.median(r.latency_ms for r in rows if r.band == band)
        print(f"{band:8} {n:>3} {avg_dl:>9} Mbps {med_lat:>11.1f} ms")
    overall = con.execute("SELECT ROUND(AVG(download_mbps), 1) FROM sample").fetchone()[0]
    print(f"\nOverall average download: {overall} Mbps")


if __name__ == "__main__":
    main()
