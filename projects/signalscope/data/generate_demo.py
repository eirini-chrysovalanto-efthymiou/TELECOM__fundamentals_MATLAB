"""Regenerate the synthetic CSV using a fixed seed; no network measurement."""

import csv
import random
from datetime import datetime, timedelta, timezone
from pathlib import Path


def main():
    rng = random.Random(42)
    start = datetime(2026, 12, 1, 9, tzinfo=timezone.utc)
    spaces = [("Library", -54, 18, 180), ("Study room", -66, 35, 100),
              ("Lecture hall", -79, 86, 35)]
    path = Path(__file__).with_name("demo_measurements.csv")
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["sample_id", "timestamp", "location", "band_ghz", "signal_dbm",
                         "latency_ms", "download_mbps", "packet_loss_pct"])
        sample = 0
        for location, signal, latency, download in spaces:
            for band in (2.4, 5):
                for minute in range(12):
                    sample += 1
                    writer.writerow([f"demo-{sample:03d}", (start + timedelta(minutes=minute)).isoformat(),
                                     location, band, round(signal + rng.uniform(-5, 5), 1),
                                     round(max(0, latency + rng.uniform(-12, 12)), 1),
                                     round(download * (1.5 if band == 5 else 1) * rng.uniform(.7, 1.2), 1),
                                     round(rng.uniform(1, 5) if location == "Lecture hall" else rng.uniform(0, 1), 2)])
    print(f"Wrote {sample} synthetic samples to {path}")


if __name__ == "__main__":
    main()
