"""09 · Static Matplotlib charts and an interactive Plotly chart."""

from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # Export figures on machines without a desktop display.
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import plotly.express as px

from .unit06_files_errors import ROOT
from .unit08_pandas import clean_orders, summarise_orders


def save_charts(clean, by_store, monthly, output_dir):
    target = Path(output_dir)
    target.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False})
    fig, axes = plt.subplots(2, 2, figsize=(11, 7), constrained_layout=True)
    axes[0, 0].bar(by_store["store_name"], by_store["revenue"], color=["#3266b0", "#67a79a"])
    axes[0, 0].set(title="Revenue by store", ylabel="EUR")
    axes[0, 1].plot(monthly.index, monthly.values, marker="o", color="#3266b0")
    axes[0, 1].set(title="Monthly revenue", ylabel="EUR")
    axes[0, 1].xaxis.set_major_locator(mdates.MonthLocator())
    axes[0, 1].xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))
    axes[0, 1].tick_params(axis="x", labelrotation=25)
    axes[1, 0].hist(clean["revenue"], bins=5, color="#67a79a", edgecolor="white")
    axes[1, 0].set(title="Order revenue distribution", xlabel="EUR per order", ylabel="Orders")
    axes[1, 1].scatter(clean["quantity"], clean["revenue"], color="#3266b0", alpha=0.8)
    axes[1, 1].set(title="Quantity and revenue", xlabel="Units", ylabel="EUR")
    fig.suptitle("Retail data practice · synthetic data", fontsize=16)
    static_path = target / "retail_overview.svg"
    fig.savefig(static_path, metadata={"Date": None})
    plt.close(fig)

    interactive = px.bar(by_store, x="store_name", y="revenue", color="store_name",
                         hover_data=["orders", "units"], text_auto=".2f",
                         labels={"store_name": "Store", "revenue": "Revenue (EUR)"},
                         title="Revenue by store · synthetic practice data", template="plotly_white")
    interactive.update_layout(showlegend=False)
    interactive_path = target / "revenue_interactive.html"
    # The CDN keeps the export small. This HTML needs internet to load Plotly.js.
    interactive.write_html(interactive_path, include_plotlyjs="cdn", full_html=True,
                           div_id="retail-revenue", config={"displaylogo": False})
    return static_path, interactive_path


def main():
    import pandas as pd
    raw = pd.read_csv(ROOT / "data/orders.csv", dtype={"order_id": "string"})
    clean, _ = clean_orders(raw)
    by_store, monthly = summarise_orders(clean, pd.read_csv(ROOT / "data/stores.csv"))
    for path in save_charts(clean, by_store, monthly, ROOT / "output"):
        print("Saved:", path)


if __name__ == "__main__":
    main()
