#!/usr/bin/env python3
"""Retail BI Scorecard — a tiny star-schema ETL and KPI report.

Builds dim_date, dim_product and fact_sales in SQLite, loads synthetic
sales, then computes the headline KPIs (revenue, orders, average order
value) and revenue by month and by category with plain SQL joins.
Pure standard library.

    python3 retail_scorecard.py

Synthetic data for demonstration.
"""
from __future__ import annotations
import random, sqlite3

SEED = 7
N_ORDERS = 18_420
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
MONTH_WEIGHTS = [88, 82, 97, 104, 110, 118, 96, 92, 121, 135, 150, 177]
CATEGORY_WEIGHTS = {"Electronics": 412, "Home": 268, "Grocery": 331,
                    "Apparel": 154, "Sports": 115}
CATEGORY_AOV = {"Electronics": 180, "Home": 95, "Grocery": 32,
                "Apparel": 58, "Sports": 70}  # euros, average order value

SCHEMA = """
CREATE TABLE dim_date(date_id INTEGER PRIMARY KEY, month TEXT NOT NULL);
CREATE TABLE dim_product(product_id INTEGER PRIMARY KEY, category TEXT NOT NULL);
CREATE TABLE fact_sales(
    sale_id      INTEGER PRIMARY KEY,
    date_id      INTEGER NOT NULL REFERENCES dim_date(date_id),
    product_id   INTEGER NOT NULL REFERENCES dim_product(product_id),
    revenue_cents INTEGER NOT NULL
);
"""


def build() -> sqlite3.Connection:
    rng = random.Random(SEED)
    con = sqlite3.connect(":memory:")
    con.executescript(SCHEMA)
    con.executemany("INSERT INTO dim_date VALUES (?,?)", list(enumerate(MONTHS, 1)))
    cats = list(CATEGORY_WEIGHTS)
    con.executemany("INSERT INTO dim_product VALUES (?,?)", list(enumerate(cats, 1)))

    months = list(range(1, 13))
    for sale_id in range(1, N_ORDERS + 1):
        date_id = rng.choices(months, weights=MONTH_WEIGHTS)[0]
        cat = rng.choices(cats, weights=list(CATEGORY_WEIGHTS.values()))[0]
        product_id = cats.index(cat) + 1
        aov = CATEGORY_AOV[cat]
        revenue_cents = max(100, int(rng.gauss(aov, aov * 0.35) * 100))
        con.execute("INSERT INTO fact_sales VALUES (?,?,?,?)",
                    (sale_id, date_id, product_id, revenue_cents))
    con.commit()
    return con


def euros(cents: int) -> str:
    return f"EUR {cents/100:,.0f}"


def main() -> None:
    con = build()
    revenue, orders = con.execute(
        "SELECT SUM(revenue_cents), COUNT(*) FROM fact_sales").fetchone()
    print("== Headline KPIs ==")
    print(f"Revenue         {euros(revenue)}")
    print(f"Orders          {orders:,}")
    print(f"Avg order value {euros(revenue // orders)}\n")

    print("== Revenue by month (star-schema join) ==")
    for month, rev in con.execute("""
        SELECT d.month, SUM(f.revenue_cents) AS rev
        FROM fact_sales f JOIN dim_date d ON d.date_id = f.date_id
        GROUP BY d.date_id ORDER BY d.date_id"""):
        print(f"  {month:4} {euros(rev)}")

    print("\n== Revenue by category ==")
    for cat, rev in con.execute("""
        SELECT p.category, SUM(f.revenue_cents) AS rev
        FROM fact_sales f JOIN dim_product p ON p.product_id = f.product_id
        GROUP BY p.product_id ORDER BY rev DESC"""):
        print(f"  {cat:12} {euros(rev)}")


if __name__ == "__main__":
    main()
