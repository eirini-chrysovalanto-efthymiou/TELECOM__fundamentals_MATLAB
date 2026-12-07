import csv
import json
import shutil
import sqlite3
import tempfile
import unittest
from contextlib import closing
from pathlib import Path

from etl import ROOT, build_model


class ModelTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.folder = Path(self.temp.name)
        self.source = self.folder / "source"
        shutil.copytree(ROOT / "data", self.source)

    def change_first_line(self, **changes):
        path = self.source / "order_lines.csv"
        with path.open(newline="") as handle:
            reader = csv.DictReader(handle)
            fields, rows = reader.fieldnames, list(reader)
        rows[0].update(changes)
        with path.open("w", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=fields)
            writer.writeheader()
            writer.writerows(rows)

    def test_reference_kpis_and_fact_grain(self):
        report = build_model(self.source, self.folder / "model")
        self.assertEqual(report["audit"], {"source_lines": 12, "excluded_unpaid_lines": 2, "fact_lines": 10, "date_rows": 365})
        self.assertEqual(report["kpis"], {"TotalRevenueEUR": 114.3, "Orders": 9, "Units": 34,
                                         "PayingCustomers": 4, "AverageOrderEUR": 12.7})
        self.assertEqual(report["monthly_revenue"], [["2026-01", 21.0], ["2026-02", 46.5], ["2026-03", 46.8]])
        saved = json.loads((self.folder / "model/reference_kpis.json").read_text())
        self.assertEqual(saved, report)

    def test_calendar_continuity_dimension_coverage_and_foreign_keys(self):
        model = self.folder / "model"
        build_model(self.source, model)
        with closing(sqlite3.connect(model / "warehouse.sqlite")) as conn:
            self.assertEqual(conn.execute("SELECT COUNT(*),MIN(Date),MAX(Date) FROM DimDate").fetchone(),
                             (365, "2026-01-01", "2026-12-31"))
            self.assertEqual(conn.execute("SELECT COUNT(*) FROM DimCustomer").fetchone()[0], 5)
            self.assertEqual(conn.execute("SELECT COUNT(*) FROM DimProduct").fetchone()[0], 5)
            self.assertEqual(conn.execute("PRAGMA foreign_key_check").fetchall(), [])
            sums = conn.execute("SELECT SUM(f.RevenueCents) FROM FactSales f "
                                "JOIN DimCustomer c ON c.CustomerID=f.CustomerID "
                                "JOIN DimProduct p ON p.ProductID=f.ProductID "
                                "JOIN DimDate d ON d.DateKey=f.DateKey").fetchone()[0]
            self.assertEqual(sums, 11430)

    def test_negative_or_fractional_quantity_is_rejected(self):
        for value in ["-1", "1.5", "0"]:
            with self.subTest(value=value):
                self.change_first_line(quantity=value)
                with self.assertRaises(ValueError):
                    build_model(self.source, self.folder / "bad-model")

    def test_unknown_dimension_and_invalid_date_are_rejected(self):
        self.change_first_line(customer_id="999")
        with self.assertRaisesRegex(ValueError, "Unknown dimension"):
            build_model(self.source, self.folder / "bad-model")
        self.change_first_line(customer_id="1", order_date="2026-02-30")
        with self.assertRaises(ValueError):
            build_model(self.source, self.folder / "bad-model")

    def test_duplicate_fact_grain_is_rejected(self):
        path = self.source / "order_lines.csv"
        lines = path.read_text().splitlines()
        path.write_text("\n".join(lines + [lines[1]]) + "\n")
        with self.assertRaisesRegex(ValueError, "Duplicate order/product"):
            build_model(self.source, self.folder / "bad-model")

    def test_existing_model_is_not_overwritten(self):
        output = self.folder / "model"
        build_model(self.source, output)
        before = {path.name: path.read_bytes() for path in output.iterdir()}
        with self.assertRaises(FileExistsError):
            build_model(self.source, output)
        self.assertEqual({path.name: path.read_bytes() for path in output.iterdir()}, before)


if __name__ == "__main__":
    unittest.main()
