"""08 · Inspection, selection, cleaning, apply, GroupBy, merge and dates."""

import numpy as np
import pandas as pd

from .unit06_files_errors import ROOT

REQUIRED = {"order_id", "date", "store_id", "product", "category", "quantity", "unit_price"}


def clean_orders(raw):
    """Return clean rows and an audit count; do not mutate the input.

    Identical duplicate rows are removed. A reused ID with different data is
    rejected rather than arbitrarily selecting one of the conflicting rows.
    """
    if not REQUIRED.issubset(raw.columns):
        raise ValueError("Missing order columns: " + ", ".join(sorted(REQUIRED - set(raw.columns))))
    data = raw.copy().drop_duplicates()
    duplicates = len(raw) - len(data)
    if data["order_id"].duplicated().any():
        raise ValueError("Conflicting rows share an order_id")
    text_columns = ["order_id", "store_id", "product", "category"]
    for column in text_columns:
        data[column] = data[column].astype("string").str.strip()
    # Strip before the second ID check so '1001' and ' 1001 ' cannot slip through.
    if data["order_id"].duplicated().any():
        raise ValueError("Order IDs must remain unique after normalisation")
    data["date"] = pd.to_datetime(data["date"], format="%Y-%m-%d", errors="coerce")
    for column in ["quantity", "unit_price"]:
        data[column] = pd.to_numeric(data[column], errors="coerce")
    valid_text = data[text_columns].notna().all(axis=1) & data[text_columns].ne("").all(axis=1)
    valid = (valid_text & data["date"].notna()
             & np.isfinite(data["quantity"]) & np.isfinite(data["unit_price"])
             & (data["quantity"] > 0) & (data["quantity"] % 1 == 0)
             & (data["unit_price"] >= 0))
    clean = data.loc[valid].copy()
    clean["quantity"] = clean["quantity"].astype(int)
    clean["revenue"] = clean["quantity"] * clean["unit_price"]
    clean["size_label"] = clean["quantity"].apply(lambda quantity: "bulk" if quantity >= 5 else "regular")
    audit = {"raw_rows": len(raw), "duplicate_rows": duplicates,
             "invalid_rows": len(data) - len(clean), "clean_rows": len(clean)}
    return clean.sort_values(["date", "order_id"]).reset_index(drop=True), audit


def summarise_orders(clean, stores):
    """Use a many-to-one merge so duplicate lookup keys cannot inflate totals."""
    if not {"store_id", "store_name"}.issubset(stores.columns):
        raise ValueError("Stores need store_id and store_name columns")
    merged = clean.merge(stores, on="store_id", how="left", validate="many_to_one", indicator=True)
    if merged["_merge"].ne("both").any() or merged["store_name"].isna().any():
        raise ValueError("Every order needs a known store")
    by_store = (merged.groupby("store_name", as_index=False)
                .agg(orders=("order_id", "count"), units=("quantity", "sum"), revenue=("revenue", "sum"))
                .sort_values("revenue", ascending=False).reset_index(drop=True))
    monthly = clean.set_index("date")["revenue"].resample("MS").sum().rename("revenue")
    return by_store, monthly


def main():
    raw = pd.read_csv(ROOT / "data/orders.csv", dtype={"order_id": "string"})
    stores = pd.read_csv(ROOT / "data/stores.csv")
    print("Head:\n", raw.head())
    print("Shape:", raw.shape, "\nTypes:\n", raw.dtypes)
    print("Missing values:\n", raw.isna().sum())
    clean, audit = clean_orders(raw)
    print("\nCleaning audit:", audit)
    print("loc selection:\n", clean.loc[clean["quantity"] >= 5, ["product", "quantity"]])
    print("iloc selection:\n", clean.iloc[:2, :3])
    print("Descriptive statistics:\n", clean[["quantity", "revenue"]].describe())
    by_store, monthly = summarise_orders(clean, stores)
    print("\nBy store:\n", by_store.to_string(index=False))
    print("\nMonthly revenue:\n", monthly)


if __name__ == "__main__":
    main()
