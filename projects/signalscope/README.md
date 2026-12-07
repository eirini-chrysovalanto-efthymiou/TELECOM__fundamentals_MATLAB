# SignalScope

**A small Wi-Fi analytics project: CSV → Python → SQLite → interactive HTML.**

SignalScope imports a set of connection measurements, validates the values, stores them in SQLite and produces an offline dashboard. It connects introductory telecommunications topics with Python programming, SQL aggregation and data presentation.

This is a new educational capstone-style project. The included dataset has **72 synthetic samples**, not real campus measurements. It is not a university-submitted final assignment.

## Dashboard

**Code credit:** `table_exists` is adapted from [Simon Willison’s `csvs-to-sqlite`](https://github.com/simonw/csvs-to-sqlite/blob/33b79ed80a688ceae4486ebdcca28ae689f54c03/csvs_to_sqlite/utils.py) under Apache 2.0. [Source, changes, and license details](THIRD_PARTY.md).

![SignalScope demo dashboard for the synthetic dataset](https://raw.githubusercontent.com/eirini-chrysovalanto-efthymiou/eirini-chrysovalanto-efthymiou/42eeb13863375d2cab0e55623f4899f3d2a2b996/assets/signalscope-dashboard.webp)

[Dashboard file](preview.html) · [CSV validation and storage](signalscope/storage.py) · [SQL analysis](signalscope/analysis.sql) · [Tests](tests/test_pipeline.py)

## Run it

Requires Python 3.10 or later. No pip packages, API keys or web server are needed.

From this folder:

```sh
python -m signalscope
```

Open `output/report.html` in a browser. Select a frequency band to update the charts and summary cards. Use **Print / Save PDF** to export the current view. An already generated snapshot is included as [preview.html](preview.html): download it and open it locally.

On Windows, `py` can be used in place of `python`.

```sh
python -m signalscope --input data/demo_measurements.csv --db output/demo.sqlite --output output/report.html --label "Synthetic demonstration data"
python -m unittest discover -s tests -v
```

## What it does

- Validates the CSV header, IDs, numeric ranges and timezone-aware timestamps.
- Converts timestamps to UTC before storage.
- Imports rows in a transaction. Identical repeat imports add no duplicates; a changed existing ID raises an error and rolls back that import.
- Groups measurements by space and frequency band using a SQL CTE, `CASE`, `COUNT`, `AVG` and `SUM`.
- Displays average download, latency, RSSI and loss, plus the share of flagged samples.
- Exports a responsive dashboard with embedded data, band filters and no external network requests.

The report includes **all rows currently in the chosen database**. Use a new database path for an independent dataset. Never point it at an unrelated database containing a table called `measurements`.

## Dataset format

The CSV columns must appear in this order:

```csv
sample_id,timestamp,location,band_ghz,signal_dbm,latency_ms,download_mbps,packet_loss_pct
sample-1,2026-12-01T09:00:00+00:00,Library,5,-60,20,100,0
```

| Field | Rule / unit |
| --- | --- |
| `sample_id` | Nonempty, unique measurement identifier |
| `timestamp` | ISO timestamp with an explicit timezone offset |
| `location` | Nonempty label, up to 100 characters |
| `band_ghz` | 2.4, 5 or 6 GHz |
| `signal_dbm` | RSSI reading from −130 to 0 dBm |
| `latency_ms` | Nonnegative round-trip latency in milliseconds |
| `download_mbps` | Nonnegative measured download rate in Mbps |
| `packet_loss_pct` | Packet loss from 0 to 100 percent |

The demo contains 12 samples per location/band combination for three fictional spaces and two bands. Regenerate it with `python data/generate_demo.py`; the fixed seed makes it reproducible. The generator deliberately assigns different profiles to the groups, so the resulting ranking is designed into the demo, not an experimental finding.

## Analysis and limitations

A sample is flagged when **RSSI < −75 dBm OR latency > 80 ms OR packet loss > 2%**. These illustrative thresholds are defined in [analysis.sql](signalscope/analysis.sql). A sample crossing several thresholds counts once.

Overall cards use sample-count-weighted averages across visible groups. Average RSSI is the arithmetic mean of dBm readings, not average power in watts. Bar length for download is relative to the fastest visible group; the flagged-share chart always uses a 0–100% scale.

This tool does not scan networks, collect device identifiers, run speed tests, diagnose interference or prove that one band is better. Real comparisons need a consistent measurement method and controlled conditions. The CSV is loaded into memory before import, so the project is intended for small educational datasets.

## Structure

| Path | Purpose |
| --- | --- |
| `signalscope/__main__.py` | CLI arguments and pipeline |
| `signalscope/storage.py` | Validation, transactional import and query execution |
| `signalscope/schema.sql` | Table constraints and index |
| `signalscope/analysis.sql` | Grouped SQL analysis and flagging rule |
| `signalscope/report.py` | Safe JSON embedding in the HTML template |
| `signalscope/dashboard.html` | Dashboard layout, charts and filter logic |
| `data/` | Reproducible synthetic dataset and generator |
| `tests/test_pipeline.py` | Ten tests for numerical results, imports, errors and CLI execution |
| [docs/presentation-el.md](docs/presentation-el.md) | Greek walkthrough and questions to practise |
| [THIRD_PARTY.md](THIRD_PARTY.md) | Reused helper, upstream source and license |

## Open-source reuse

The CSV-to-SQLite workflow was inspired by Simon Willison's [csvs-to-sqlite](https://github.com/simonw/csvs-to-sqlite). One small helper, `table_exists`, is adapted from that project under Apache-2.0. Its source, changes and license are recorded in [THIRD_PARTY.md](THIRD_PARTY.md). The domain-specific validation, SQL analysis, dashboard and tests were added for SignalScope. This is not a fork of the complete upstream project and does not depend on it.
