"""Build a small star schema and CSV model from synthetic retail source files.

Standard library only. This validates data and SQL reference KPIs; it does not
execute DAX, Power Query M, Tableau calculations or their desktop applications.
"""

import argparse
import csv
import json
import sqlite3
from contextlib import closing
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def read_rows(path):
    with Path(path).open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def build_model(source_dir, output_dir):
    source, output = Path(source_dir), Path(output_dir)
    customer_rows = read_rows(source / "customers.csv")
    product_rows = read_rows(source / "products.csv")
    raw = read_rows(source / "order_lines.csv")
    customers = [(int(r["customer_id"]), r["customer_name"], r["city"] or None) for r in customer_rows]
    products = [(int(r["product_id"]), r["product_name"], r["category"], int(r["list_price_cents"])) for r in product_rows]
    customer_ids, product_ids = {r[0] for r in customers}, {r[0] for r in products}
    if len(customer_ids) != len(customers) or len(product_ids) != len(products):
        raise ValueError("Duplicate dimension keys")
    facts, observed_dates, seen = [], [], set()
    order_headers = {}
    excluded = 0
    for row in raw:
        order_id, product_id, customer_id = (int(row[key]) for key in ("order_id", "product_id", "customer_id"))
        day = date.fromisoformat(row["order_date"])
        if day.isoformat() != row["order_date"]:
            raise ValueError("Dates must use YYYY-MM-DD")
        quantity, cents = int(row["quantity"]), int(row["unit_price_cents"])
        if quantity <= 0 or cents < 0 or quantity * cents > 2**63 - 1:
            raise ValueError("Invalid quantity or price")
        if customer_id not in customer_ids or product_id not in product_ids:
            raise ValueError("Unknown dimension key")
        key = (order_id, product_id)
        if key in seen:
            raise ValueError("Duplicate order/product grain")
        seen.add(key)
        header = (customer_id, day, row["status"])
        if order_id in order_headers and order_headers[order_id] != header:
            raise ValueError("Conflicting order header")
        order_headers[order_id] = header
        if row["status"] not in ("paid", "pending", "cancelled"):
            raise ValueError("Unknown order status")
        if row["status"] != "paid":
            excluded += 1
            continue
        facts.append((order_id, product_id, customer_id, int(day.strftime("%Y%m%d")), quantity, cents, quantity * cents))
        observed_dates.append(day)
    if not facts:
        raise ValueError("No paid sales to analyse")
    dates = []
    day, end = date(min(observed_dates).year, 1, 1), date(max(observed_dates).year, 12, 31)
    while day <= end:
        dates.append((int(day.strftime("%Y%m%d")), day.isoformat(), day.year, day.month,
                      day.strftime("%Y-%m"), (day.month - 1) // 3 + 1))
        day += timedelta(days=1)
    with closing(sqlite3.connect(":memory:")) as conn:
        conn.executescript((ROOT / "warehouse/schema.sql").read_text())
        with conn:
            conn.executemany("INSERT INTO DimCustomer VALUES (?,?,?)", customers)
            conn.executemany("INSERT INTO DimProduct VALUES (?,?,?,?)", products)
            conn.executemany("INSERT INTO DimDate VALUES (?,?,?,?,?,?)", dates)
            conn.executemany("INSERT INTO FactSales VALUES (?,?,?,?,?,?,?)", facts)
        kpi_cursor = conn.execute((ROOT / "warehouse/kpis.sql").read_text())
        kpis = dict(zip([c[0] for c in kpi_cursor.description], kpi_cursor.fetchone()))
        monthly = [list(row) for row in conn.execute(
            "SELECT d.YearMonth, SUM(f.RevenueCents) / 100.0 FROM FactSales f "
            "JOIN DimDate d ON d.DateKey=f.DateKey GROUP BY d.YearMonth ORDER BY d.YearMonth")]
        audit = {"source_lines": len(raw), "excluded_unpaid_lines": excluded,
                 "fact_lines": len(facts), "date_rows": len(dates)}
        report = {"dataset": "Synthetic retail practice data", "audit": audit, "kpis": kpis, "monthly_revenue": monthly}
        output.mkdir(parents=True, exist_ok=True)
        database = output / "warehouse.sqlite"
        with database.open("xb"):
            pass
        with closing(sqlite3.connect(database)) as destination:
            conn.backup(destination)
        for table in ("DimCustomer", "DimProduct", "DimDate", "FactSales"):
            cursor = conn.execute(f'SELECT * FROM "{table}" ORDER BY 1, 2')
            with (output / f"{table}.csv").open("x", encoding="utf-8", newline="") as handle:
                writer = csv.writer(handle)
                writer.writerow([c[0] for c in cursor.description])
                writer.writerows(cursor)
        with (output / "reference_kpis.json").open("x", encoding="utf-8") as handle:
            json.dump(report, handle, indent=2, allow_nan=False)
            handle.write("\n")
    return report


def main():
    parser = argparse.ArgumentParser(description="Build CSV dimensions, sales fact table and SQLite reference KPIs")
    parser.add_argument("--source", type=Path, default=ROOT / "data")
    parser.add_argument("--output", type=Path, default=ROOT / "output/model")
    args = parser.parse_args()
    try:
        report = build_model(args.source, args.output)
    except (ValueError, KeyError, OSError, sqlite3.Error) as error:
        parser.exit(1, f"Error: {error}\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
