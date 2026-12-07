import csv
import json
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from contextlib import closing
from pathlib import Path

from signalscope.report import render_report
from signalscope.storage import FIELDS, analyse, import_measurements, read_measurements, table_exists

ROOT = Path(__file__).resolve().parents[1]


class PipelineTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.folder = Path(self.temp.name)
        self.csv_path = self.folder / "input.csv"

    def write_csv(self, rows, fields=FIELDS):
        with self.csv_path.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(fields)
            writer.writerows(rows)

    def row(self, sample_id="a", **changes):
        values = dict(zip(FIELDS, [sample_id, "2026-01-01T10:00:00+02:00",
                                  "Library", 5, -60, 20, 100, 0]))
        values.update(changes)
        return [values[key] for key in FIELDS]

    def test_timezone_and_known_aggregates(self):
        self.write_csv([self.row(), self.row("b", signal_dbm=-80, download_mbps=20),
                        self.row("c", latency_ms=90, packet_loss_pct=3)])
        records = read_measurements(self.csv_path)
        self.assertEqual(records[0][1], "2026-01-01T08:00:00+00:00")
        with closing(sqlite3.connect(":memory:")) as conn:
            self.assertEqual(import_measurements(conn, records), 3)
            group, = analyse(conn)
        self.assertEqual(group["samples"], 3)
        self.assertEqual(group["flagged_samples"], 2)  # two failures in c count once
        self.assertAlmostEqual(group["avg_download_mbps"], 220 / 3)
        self.assertAlmostEqual(group["flagged_pct"], 200 / 3)

    def test_threshold_boundaries_are_not_flagged(self):
        self.write_csv([self.row(signal_dbm=-75, latency_ms=80, packet_loss_pct=2)])
        with closing(sqlite3.connect(":memory:")) as conn:
            import_measurements(conn, read_measurements(self.csv_path))
            self.assertEqual(analyse(conn)[0]["flagged_samples"], 0)

    def test_reimport_is_idempotent(self):
        self.write_csv([self.row()])
        records = read_measurements(self.csv_path)
        with closing(sqlite3.connect(":memory:")) as conn:
            self.assertEqual(import_measurements(conn, records), 1)
            self.assertEqual(import_measurements(conn, records), 0)

    def test_conflicting_import_rolls_back_new_rows(self):
        self.write_csv([self.row()])
        original = read_measurements(self.csv_path)
        with closing(sqlite3.connect(":memory:")) as conn:
            import_measurements(conn, original)
            self.write_csv([self.row("new"), self.row(download_mbps=999)])
            with self.assertRaisesRegex(ValueError, "different data"):
                import_measurements(conn, read_measurements(self.csv_path))
            self.assertEqual(conn.execute("SELECT COUNT(*) FROM measurements").fetchone()[0], 1)
            self.assertEqual(conn.execute("SELECT download_mbps FROM measurements").fetchone()[0], 100)

    def test_invalid_inputs_include_csv_line(self):
        cases = [{"signal_dbm": "NaN"}, {"latency_ms": "inf"}, {"band_ghz": 3},
                 {"packet_loss_pct": 101}, {"download_mbps": -1},
                 {"timestamp": "2026-01-01T10:00:00"}, {"location": " "}]
        for changes in cases:
            with self.subTest(changes=changes):
                self.write_csv([self.row(**changes)])
                with self.assertRaisesRegex(ValueError, "CSV line 2"):
                    read_measurements(self.csv_path)

    def test_duplicate_ids_and_wrong_columns(self):
        self.write_csv([self.row(), self.row()])
        with self.assertRaisesRegex(ValueError, "duplicate"):
            read_measurements(self.csv_path)
        self.write_csv([], fields=("wrong",))
        with self.assertRaisesRegex(ValueError, "columns"):
            read_measurements(self.csv_path)
        self.write_csv([])
        with self.assertRaisesRegex(ValueError, "no measurements"):
            read_measurements(self.csv_path)

    def test_table_check_treats_name_as_data(self):
        with closing(sqlite3.connect(":memory:")) as conn:
            conn.execute("CREATE TABLE safe (value TEXT)")
            self.assertTrue(table_exists(conn, "safe"))
            self.assertFalse(table_exists(conn, "safe' OR 1=1 --"))

    def test_report_does_not_allow_script_breakout(self):
        attack = '</script><script>alert("test")</script>'
        html = render_report([{"location": attack}], attack)
        self.assertNotIn(attack, html)
        payload = html.split('<script id="report-data" type="application/json">')[1].split('</script>')[0]
        self.assertEqual(json.loads(payload)["label"], attack)

    def test_cli_builds_report_and_can_run_twice(self):
        self.write_csv([self.row()])
        db, report = self.folder / "demo.sqlite", self.folder / "report.html"
        command = [sys.executable, "-m", "signalscope", "--input", str(self.csv_path),
                   "--db", str(db), "--output", str(report)]
        first = subprocess.run(command, cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(first.returncode, 0, first.stderr)
        self.assertIn("Imported 1", first.stdout)
        self.assertIn("SignalScope", report.read_text(encoding="utf-8"))
        second = subprocess.run(command, cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(second.returncode, 0, second.stderr)
        self.assertIn("Imported 0", second.stdout)

    def test_bad_csv_does_not_create_database(self):
        self.write_csv([self.row(latency_ms=-1)])
        db = self.folder / "bad.sqlite"
        result = subprocess.run([sys.executable, "-m", "signalscope", "--input",
                                 str(self.csv_path), "--db", str(db)],
                                cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(result.returncode, 1)
        self.assertFalse(db.exists())
        self.assertIn("CSV line 2", result.stderr)


if __name__ == "__main__":
    unittest.main()
