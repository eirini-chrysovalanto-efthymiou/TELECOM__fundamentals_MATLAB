import json
import tempfile
import unittest
from pathlib import Path

import numpy as np
import pandas as pd

from python_practice.unit01_basics import item_total
from python_practice.unit02_collections import count_products
from python_practice.unit03_control_flow import stock_status, take_until_limit
from python_practice.unit04_functions import describe_values, discounted_price
from python_practice.unit05_regex import extract_codes, normalise_spaces, valid_product_code
from python_practice.unit06_files_errors import ROOT, parse_quantity, read_csv_rows, write_json
from python_practice.unit07_numpy import array_examples, standardise_columns
from python_practice.unit08_pandas import clean_orders, summarise_orders
from python_practice.unit10_case_study import run_analysis


class CorePythonTests(unittest.TestCase):
    def test_numeric_example_and_negative_input(self):
        self.assertEqual(item_total(3.5, 2), 7)
        with self.assertRaises(ValueError):
            item_total(-1, 2)

    def test_normalised_counts_and_empty_entries(self):
        self.assertEqual(count_products(["Pen", " pen ", "", "Mug"]), {"pen": 2, "mug": 1})
        self.assertEqual(count_products([]), {})

    def test_conditions_cover_stock_boundaries(self):
        self.assertEqual([stock_status(n) for n in [0, 1, 4, 5]],
                         ["out of stock", "low stock", "low stock", "available"])
        with self.assertRaises(ValueError):
            stock_status(-1)

    def test_break_and_continue_have_different_effects(self):
        self.assertEqual(take_until_limit([3.5, -1, 1.2, 8, 2], 10), ([3.5, 1.2], 4.7))
        self.assertEqual(take_until_limit([2, 3], 5), ([2, 3], 5))

    def test_functions_handle_empty_and_nonfinite_data(self):
        result = describe_values([1, 2, 3, 10])
        self.assertEqual(result["mean"], 4)
        self.assertEqual(result["median"], 2.5)
        for values in [[], [np.nan], [np.inf]]:
            with self.subTest(values=values), self.assertRaises(ValueError):
                describe_values(values)

    def test_discount_boundaries(self):
        self.assertAlmostEqual(discounted_price(12, 20), 9.6)
        self.assertEqual(discounted_price(12, 100), 0)
        for percent in [-1, 101, np.nan]:
            with self.subTest(percent=percent), self.assertRaises(ValueError):
                discounted_price(12, percent)

    def test_regex_validates_entire_codes(self):
        self.assertTrue(valid_product_code("AB-123"))
        for value in ["AB-1234", "ab-123", "XAB-123", "AB-123\n"]:
            self.assertFalse(valid_product_code(value))
        self.assertEqual(extract_codes("AB-123 CD-456 XX-1234 XAB-123"), ["AB-123", "CD-456"])
        self.assertEqual(normalise_spaces("  a\tb\nc  "), "a b c")

    def test_quantity_errors_and_json_roundtrip(self):
        self.assertEqual(parse_quantity("2"), 2)
        for text in ["", "1.5", "-1", None]:
            with self.subTest(text=text), self.assertRaises(ValueError):
                parse_quantity(text)
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "nested/result.json"
            write_json(path, {"label": "Δοκιμή", "count": 2})
            self.assertEqual(json.loads(path.read_text(encoding="utf-8"))["label"], "Δοκιμή")
        self.assertEqual(len(read_csv_rows(ROOT / "data/orders.csv")), 14)


class NumPyTests(unittest.TestCase):
    def test_axes_masks_and_matrix_product(self):
        result = array_examples()
        np.testing.assert_array_equal(result["row_sums"], [10, 26, 42])
        np.testing.assert_array_equal(result["column_means"], [5, 6, 7, 8])
        np.testing.assert_array_equal(result["above_six"], [7, 8, 9, 10, 11, 12])
        self.assertEqual(result["matrix_product"][0, 0], 30)

    def test_standardised_columns_and_constant_column(self):
        source = np.array([[1., 5.], [2., 5.], [3., 5.]])
        original = source.copy()
        result = standardise_columns(source)
        np.testing.assert_allclose(result.mean(axis=0), [0, 0], atol=1e-12)
        self.assertAlmostEqual(result[:, 0].std(), 1)
        np.testing.assert_array_equal(result[:, 1], [0, 0, 0])
        np.testing.assert_array_equal(source, original)

    def test_bad_array_inputs(self):
        for values in [[], [1, 2], [[np.nan]], [[np.inf]], np.empty((2, 0))]:
            with self.subTest(values=values), self.assertRaises(ValueError):
                standardise_columns(values)


class DataAnalysisTests(unittest.TestCase):
    def setUp(self):
        self.raw = pd.read_csv(ROOT / "data/orders.csv", dtype={"order_id": "string"})
        self.stores = pd.read_csv(ROOT / "data/stores.csv")

    def test_cleaning_audit_and_no_input_mutation(self):
        before = self.raw.copy(deep=True)
        clean, audit = clean_orders(self.raw)
        self.assertEqual(audit, {"raw_rows": 14, "duplicate_rows": 1, "invalid_rows": 3, "clean_rows": 10})
        self.assertAlmostEqual(clean["revenue"].sum(), 114.3)
        self.assertEqual(clean["quantity"].sum(), 34)
        self.assertEqual(clean["size_label"].eq("bulk").sum(), 2)
        pd.testing.assert_frame_equal(before, self.raw)

    def test_grouped_and_monthly_results(self):
        clean, _ = clean_orders(self.raw)
        by_store, monthly = summarise_orders(clean, self.stores)
        self.assertEqual(by_store.iloc[0]["store_name"], "City shop")
        np.testing.assert_allclose(by_store["revenue"], [62.8, 51.5])
        np.testing.assert_allclose(monthly.values, [21, 46.5, 46.8])
        self.assertEqual(monthly.index.strftime("%Y-%m-%d").tolist(),
                         ["2026-01-01", "2026-02-01", "2026-03-01"])

    def test_conflicting_order_ids_are_not_silently_removed(self):
        changed = self.raw.iloc[[0]].copy()
        changed["quantity"] = 999
        with self.assertRaisesRegex(ValueError, "Conflicting"):
            clean_orders(pd.concat([self.raw, changed], ignore_index=True))

    def test_missing_columns(self):
        with self.assertRaisesRegex(ValueError, "Missing order columns"):
            clean_orders(self.raw.drop(columns="quantity"))

    def test_invalid_finite_and_fractional_quantities_are_dropped(self):
        rows = self.raw.iloc[:3].copy()
        rows["quantity"] = [np.inf, 1.5, 0]
        clean, audit = clean_orders(rows)
        self.assertTrue(clean.empty)
        self.assertEqual(audit["invalid_rows"], 3)

    def test_store_join_rejects_missing_or_duplicate_keys(self):
        clean, _ = clean_orders(self.raw)
        with self.assertRaisesRegex(ValueError, "known store"):
            summarise_orders(clean, self.stores.iloc[:1])
        with self.assertRaises(pd.errors.MergeError):
            summarise_orders(clean, pd.concat([self.stores, self.stores]))

    def test_complete_case_exports_consistent_reports(self):
        with tempfile.TemporaryDirectory() as folder:
            summary = run_analysis(ROOT / "data/orders.csv", ROOT / "data/stores.csv", folder)
            self.assertEqual(summary["total_revenue_eur"], 114.3)
            self.assertEqual(summary["mean_order_revenue_eur"], 11.43)
            self.assertEqual(summary["total_units"], 34)
            saved = json.loads((Path(folder) / "summary.json").read_text())
            self.assertEqual(saved, summary)
            clean_csv = pd.read_csv(Path(folder) / "clean_orders.csv")
            self.assertEqual(len(clean_csv), 10)
            self.assertAlmostEqual(clean_csv["revenue"].sum(), summary["total_revenue_eur"])
            self.assertIn("<svg", (Path(folder) / "retail_overview.svg").read_text())
            html = (Path(folder) / "revenue_interactive.html").read_text()
            self.assertIn("cdn.plot.ly", html)
            self.assertIn("retail-revenue", html)

    def test_no_valid_orders_is_a_clear_error(self):
        with tempfile.TemporaryDirectory() as folder:
            bad = Path(folder) / "bad.csv"
            raw = self.raw.iloc[:1].copy()
            raw["quantity"] = -1
            raw.to_csv(bad, index=False)
            with self.assertRaisesRegex(ValueError, "No valid orders"):
                run_analysis(bad, ROOT / "data/stores.csv", Path(folder) / "output")


if __name__ == "__main__":
    unittest.main()
