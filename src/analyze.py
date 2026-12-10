"""Prepare customer, category, and monthly metrics for reporting."""

from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data" / "retail_orders.csv"
OUTPUT = ROOT / "outputs"


def make_metrics(df: pd.DataFrame) -> dict[str, pd.DataFrame]:
    df["order_date"] = pd.to_datetime(df["order_date"])
    df["month"] = df["order_date"].dt.to_period("M").astype(str)
    customer = df.groupby(["customer_id", "segment", "region"], as_index=False).agg(
        orders=("order_id", "nunique"), revenue=("net_value", "sum"), avg_order_value=("net_value", "mean"),
        categories=("category", "nunique"), last_order=("order_date", "max"))
    customer["customer_status"] = customer["orders"].map(lambda x: "Repeat" if x >= 2 else "One-time")
    customer["value_tier"] = pd.qcut(customer["revenue"], 3, labels=["Developing", "Growing", "High Value"], duplicates="drop")

    category = df.groupby("category", as_index=False).agg(orders=("order_id", "nunique"), customers=("customer_id", "nunique"), revenue=("net_value", "sum"), avg_discount=("discount_rate", "mean"))
    category["revenue_per_customer"] = category["revenue"] / category["customers"]

    monthly = df.groupby(["month", "channel"], as_index=False).agg(orders=("order_id", "nunique"), customers=("customer_id", "nunique"), revenue=("net_value", "sum"), units=("quantity", "sum"))
    return {"customer_metrics": customer, "category_metrics": category, "monthly_metrics": monthly}


if __name__ == "__main__":
    if not INPUT.exists():
        raise SystemExit("Run generate_data.py first.")
    OUTPUT.mkdir(exist_ok=True)
    for name, frame in make_metrics(pd.read_csv(INPUT)).items():
        frame.to_csv(OUTPUT / f"{name}.csv", index=False)
        print(f"Wrote {len(frame):,} rows to outputs/{name}.csv")
