"""10 · Combine validation, cleaning, statistics, grouping and visualisation."""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from .unit06_files_errors import ROOT, write_json
from .unit08_pandas import clean_orders, summarise_orders
from .unit09_visualisation import save_charts


def run_analysis(orders_path, stores_path, output_dir):
    target = Path(output_dir)
    if target.resolve() in (Path(orders_path).resolve(), Path(stores_path).resolve()):
        raise ValueError("Output must be a directory distinct from input files")
    raw = pd.read_csv(orders_path, dtype={"order_id": "string"})
    stores = pd.read_csv(stores_path)
    clean, audit = clean_orders(raw)
    if clean.empty:
        raise ValueError("No valid orders remain after cleaning")
    by_store, monthly = summarise_orders(clean, stores)
    revenue = clean["revenue"].to_numpy(dtype=float)
    summary = {"dataset": "Educational retail dataset; see input files for provenance",
               "audit": audit, "total_revenue_eur": round(float(revenue.sum()), 2),
               "mean_order_revenue_eur": round(float(revenue.mean()), 2),
               "median_order_revenue_eur": round(float(np.median(revenue)), 2),
               "total_units": int(clean["quantity"].sum()),
               "top_store": str(by_store.iloc[0]["store_name"])}
    target.mkdir(parents=True, exist_ok=True)
    clean.to_csv(target / "clean_orders.csv", index=False, date_format="%Y-%m-%d")
    by_store.to_csv(target / "revenue_by_store.csv", index=False, float_format="%.2f")
    monthly.to_csv(target / "monthly_revenue.csv", date_format="%Y-%m-%d", float_format="%.2f")
    write_json(target / "summary.json", summary)
    save_charts(clean, by_store, monthly, target)
    return summary


def main():
    parser = argparse.ArgumentParser(description="Run the complete retail analysis practice case")
    parser.add_argument("--orders", type=Path, default=ROOT / "data/orders.csv")
    parser.add_argument("--stores", type=Path, default=ROOT / "data/stores.csv")
    parser.add_argument("--output", type=Path, default=ROOT / "output/case_study")
    args = parser.parse_args()
    try:
        summary = run_analysis(args.orders, args.stores, args.output)
    except (ValueError, OSError, pd.errors.ParserError, pd.errors.MergeError) as error:
        parser.exit(1, f"Error: {error}\n")
    print("Cleaning:", summary["audit"])
    print(f"Total revenue: {summary['total_revenue_eur']:.2f} EUR")
    print("Top store:", summary["top_store"])
    print("Reports saved to:", args.output)


if __name__ == "__main__":
    main()
