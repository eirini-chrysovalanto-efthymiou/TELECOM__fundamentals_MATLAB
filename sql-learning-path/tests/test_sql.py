import json
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from contextlib import closing
from pathlib import Path

from sql_practice.runner import ROOT, UNITS, build_database, execute_unit, named_statements, open_practice_db, run_units


class QueryResultsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.results = run_units(sorted(UNITS))

    def rows(self, unit, name):
        return next(result["rows"] for result in self.results[unit] if result["name"] == name)

    def test_all_ten_units_and_every_statement_execute(self):
        self.assertEqual(list(self.results), [f"{n:02d}" for n in range(1, 11)])
        self.assertEqual(sum(map(len, self.results.values())), 50)
        self.assertEqual(sum(bool(result["columns"]) for unit in self.results.values() for result in unit), 37)

    def test_select_sort_limit_and_distinct(self):
        self.assertEqual(self.rows("01", "latest_paid_orders"),
                         [[1009, "2026-03-10", 4], [1008, "2026-03-08", 3], [1007, "2026-03-05", 2]])
        self.assertEqual(self.rows("01", "distinct_categories"), [["Accessories"], ["Home"], ["Stationery"]])

    def test_filtering_dates_and_null(self):
        self.assertEqual(self.rows("02", "affordable_stationery"), [["Pen", 120], ["Notebook", 350]])
        self.assertEqual(self.rows("02", "selected_cities"), [["Alex", "Ioannina"], ["Dana", "Athens"], ["Sam", None]])
        self.assertEqual([row[0] for row in self.rows("02", "february_paid_orders")], [1003, 1004, 1005])
        self.assertEqual(self.rows("02", "names_starting_with_n"), [["Notebook"]])

    def test_scalar_functions_and_case(self):
        self.assertEqual(self.rows("03", "text_and_nulls")[3], [4, "SAM", "Unknown", 3])
        self.assertEqual(self.rows("03", "price_labels")[0], ["Notebook", 3.5, "under 5 EUR"])
        self.assertEqual(self.rows("03", "order_months")[0], [1001, "2026-01", "p"])

    def test_aggregation_does_not_count_item_lines_as_orders(self):
        self.assertEqual(self.rows("04", "paid_order_statistics"), [[9, 10, 34, 11430]])
        self.assertEqual(self.rows("04", "null_count_difference"), [[5, 4]])
        self.assertEqual(self.rows("04", "repeat_customers"), [[1, 3], [2, 2], [3, 3]])
        self.assertEqual(self.rows("04", "orders_by_status"), [["cancelled", 1], ["paid", 9], ["pending", 1]])

    def test_joins_preserve_customers_with_no_orders(self):
        rows = self.rows("05", "customers_including_zero_orders")
        self.assertEqual(rows, [[1, "Alex", 3], [2, "Dana", 2], [3, "Niki", 3], [4, "Sam", 1], [5, "Zoe", 0]])
        details = self.rows("05", "paid_order_details")
        self.assertEqual(len(details), 10)
        self.assertEqual(sum(row[-1] for row in details), 11430)
        self.assertEqual(self.rows("05", "products_never_ordered"), [[5, "Sticker"]])

    def test_subqueries_and_join_counts_agree(self):
        self.assertEqual(self.rows("06", "above_average_list_price"), [["Mug", 800], ["Bottle", 1200]])
        self.assertEqual(self.rows("06", "customers_with_paid_orders"), [[1, "Alex"], [2, "Dana"], [3, "Niki"], [4, "Sam"]])
        self.assertEqual(self.rows("06", "customers_without_orders"), [[5, "Zoe"]])
        self.assertEqual(self.rows("06", "correlated_order_count"), self.rows("05", "customers_including_zero_orders"))

    def test_cte_and_derived_table_are_equivalent(self):
        expected = [[2, "Dana", 3800], [1, "Alex", 3700], [3, "Niki", 3450], [4, "Sam", 480], [5, "Zoe", 0]]
        self.assertEqual(self.rows("07", "customer_revenue_cte"), expected)
        self.assertEqual(self.rows("07", "same_revenue_with_derived_table"), expected)
        self.assertEqual(self.rows("07", "large_paid_orders"), [[1004, 2400], [1006, 1600], [1007, 1400], [1001, 1300]])

    def test_window_ranks_handle_ties(self):
        indexed = {row[0]: row for row in self.rows("08", "order_ranks_with_ties")}
        self.assertEqual(indexed[1005], [1005, 1200, 5, 5, 5])
        self.assertEqual(indexed[1008], [1008, 1200, 6, 5, 5])
        self.assertEqual(indexed[1003], [1003, 1050, 7, 7, 6])

    def test_running_totals_reset_for_each_customer(self):
        rows = self.rows("08", "customer_running_totals")
        self.assertEqual([row[-1] for row in rows if row[0] == 1], [1300, 2100, 3700])
        self.assertEqual([row[-1] for row in rows if row[0] == 3], [1050, 2250, 3450])
        self.assertEqual(self.rows("08", "month_over_month_change"),
                         [["2026-01", 2100, None, None], ["2026-02", 4650, 2100, 2550], ["2026-03", 4680, 4650, 30]])

    def test_crud_delete_savepoint_rollback_and_commit(self):
        self.assertEqual(self.rows("09", "read_inserted_product"), [[99, "Practice folder", 400]])
        self.assertEqual(self.rows("09", "read_updated_product"), [[99, 450]])
        self.assertEqual(self.rows("09", "count_after_delete"), [[0]])
        self.assertEqual(self.rows("09", "read_restored_product"), [[99, 450]])
        self.assertEqual(self.rows("09", "count_after_rollback"), [[0]])
        self.assertEqual(self.rows("09", "read_committed_note"), [["COMMIT keeps this row in the current connection"]])

    def test_final_case_totals_reconcile(self):
        self.assertEqual(self.rows("10", "paid_sales_overview"), [[9, 4, 34, 11430, 1270.0]])
        self.assertEqual(self.rows("10", "monthly_paid_revenue"),
                         [["2026-01", 2, 2100], ["2026-02", 3, 4650], ["2026-03", 4, 4680]])
        customers = self.rows("10", "all_customers_revenue")
        products = self.rows("10", "product_revenue_including_unsold")
        self.assertEqual(sum(row[-1] for row in customers), 11430)
        self.assertEqual(sum(row[-1] for row in products), 11430)
        self.assertEqual(products, [["Bottle", "Home", 3, 3600], ["Notebook", "Stationery", 9, 3150],
                                    ["Mug", "Home", 3, 2400], ["Pen", "Stationery", 19, 2280],
                                    ["Sticker", "Accessories", 0, 0]])


class IntegrityAndRunnerTests(unittest.TestCase):
    def setUp(self):
        self.conn = open_practice_db()
        self.addCleanup(self.conn.close)

    def test_foreign_keys_and_referenced_deletes(self):
        self.assertEqual(self.conn.execute("PRAGMA foreign_keys").fetchone()[0], 1)
        with self.assertRaises(sqlite3.IntegrityError):
            self.conn.execute("INSERT INTO orders VALUES (9999, 999, '2026-01-01', 'paid')")
        with self.assertRaises(sqlite3.IntegrityError):
            self.conn.execute("DELETE FROM customers WHERE customer_id = 1")

    def test_constraints_reject_bad_quantities_prices_and_status(self):
        invalid = [(-1, 100), (0, 100), (1.5, 100), (1, -1), (1, 0.5)]
        for quantity, cents in invalid:
            with self.subTest(quantity=quantity, cents=cents), self.assertRaises(sqlite3.IntegrityError):
                self.conn.execute("INSERT INTO order_items VALUES (1001, 5, ?, ?)", (quantity, cents))
        with self.assertRaises(sqlite3.IntegrityError):
            self.conn.execute("UPDATE orders SET status='unknown' WHERE order_id=1001")
        with self.assertRaises(sqlite3.IntegrityError):
            self.conn.execute("UPDATE products SET list_price_cents=0.5 WHERE product_id=1")

    def test_duplicate_keys_are_rejected(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.conn.execute("INSERT INTO order_items VALUES (1001, 1, 1, 350)")
        with self.assertRaises(sqlite3.IntegrityError):
            self.conn.execute("INSERT INTO products VALUES (99, 'Notebook', 'Stationery', 350)")

    def test_crud_restores_all_main_tables_and_removes_temp_table(self):
        before = list(self.conn.iterdump())
        execute_unit(self.conn, UNITS["09"])
        self.assertEqual(list(self.conn.iterdump()), before)
        self.assertFalse(self.conn.in_transaction)
        self.assertEqual(self.conn.execute("SELECT COUNT(*) FROM sqlite_temp_master").fetchone()[0], 0)

    def test_historical_revenue_uses_sale_price_not_current_catalogue(self):
        self.conn.execute("UPDATE products SET list_price_cents=9999 WHERE product_id=1")
        results = execute_unit(self.conn, UNITS["10"])
        self.assertEqual(results[0]["rows"][0][3], 11430)

    def test_pending_order_is_excluded_until_paid(self):
        self.conn.execute("UPDATE orders SET status='paid' WHERE order_id=1010")
        overview = execute_unit(self.conn, UNITS["10"])[0]["rows"][0]
        self.assertEqual(overview[0], 10)
        self.assertEqual(overview[3], 12130)

    def test_final_case_keeps_paid_orders_without_item_lines(self):
        self.conn.execute("INSERT INTO orders VALUES (9999, 5, '2026-03-20', 'paid')")
        results = execute_unit(self.conn, UNITS["10"])
        overview = results[0]["rows"][0]
        self.assertEqual(overview, [10, 5, 34, 11430, 1143.0])
        self.assertEqual(results[1]["rows"][-1], ["2026-03", 5, 4680])
        self.assertEqual(results[2]["rows"][-1], [5, "Zoe", 1, 0])

    def test_loader_checks_labels_and_complete_statements(self):
        for text in ["SELECT 1;", "-- name: x\nSELECT 1", "-- name: x\nSELECT 1;\n-- name: x\nSELECT 2;"]:
            with self.subTest(text=text), self.assertRaises(ValueError):
                named_statements(text)
        self.assertEqual(named_statements("-- name: example\nSELECT 'a;b';")[0][1], "SELECT 'a;b';")

    def test_execution_error_rolls_back_active_transaction(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "broken.sql"
            path.write_text("-- name: start\nBEGIN;\n-- name: insert\n"
                            "INSERT INTO products VALUES (99, 'Test', 'Test', 1);\n"
                            "-- name: broken\nSELECT * FROM missing_table;", encoding="utf-8")
            with self.assertRaisesRegex(RuntimeError, "broken.sql / broken"):
                execute_unit(self.conn, path)
        self.assertFalse(self.conn.in_transaction)
        self.assertEqual(self.conn.execute("SELECT COUNT(*) FROM products WHERE product_id=99").fetchone()[0], 0)

    def test_exported_database_is_usable_and_cannot_replace_existing_file(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "practice.sqlite"
            build_database(path)
            with closing(sqlite3.connect(path)) as conn:
                self.assertEqual(conn.execute("SELECT COUNT(*) FROM orders").fetchone()[0], 11)
            before = path.read_bytes()
            with self.assertRaises(FileExistsError):
                build_database(path)
            self.assertEqual(path.read_bytes(), before)

    def test_cli_runs_all_and_exports_results(self):
        with tempfile.TemporaryDirectory() as folder:
            export = Path(folder) / "results.json"
            command = [sys.executable, "-m", "sql_practice", "--all", "--export", str(export)]
            result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            payload = json.loads(export.read_text())
            self.assertEqual(len(payload), 10)
            self.assertIn("Unit 10: 4 statements", result.stdout)
            second = subprocess.run(command, cwd=ROOT, capture_output=True, text=True)
            self.assertEqual(second.returncode, 1)
            self.assertEqual(json.loads(export.read_text()), payload)


if __name__ == "__main__":
    unittest.main()
