"""Create a deterministic synthetic retail order dataset."""

from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "retail_orders.csv"


def build_dataset(seed: int = 42, customers: int = 900, orders: int = 5200) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    customer_ids = [f"C{n:04d}" for n in range(1, customers + 1)]
    segments = rng.choice(["Everyday", "Premium", "Value"], customers, p=[0.58, 0.22, 0.20])
    regions = rng.choice(["North", "South", "East", "West"], customers)
    signup = pd.Timestamp("2024-01-01") + pd.to_timedelta(rng.integers(0, 540, customers), unit="D")
    customer = pd.DataFrame({"customer_id": customer_ids, "segment": segments, "region": regions, "signup_date": signup})

    chosen = rng.choice(customer_ids, orders, replace=True)
    base = pd.DataFrame({"customer_id": chosen})
    base["order_id"] = [f"O{n:06d}" for n in range(1, orders + 1)]
    base["order_date"] = pd.Timestamp("2025-01-01") + pd.to_timedelta(rng.integers(0, 365, orders), unit="D")
    base["category"] = rng.choice(["Home", "Beauty", "Electronics", "Apparel", "Grocery"], orders, p=[.20, .16, .18, .24, .22])
    base["channel"] = rng.choice(["Web", "Mobile", "Store"], orders, p=[.42, .34, .24])
    base["payment_method"] = rng.choice(["Card", "Wallet", "Bank Transfer"], orders, p=[.52, .31, .17])
    base["quantity"] = rng.integers(1, 5, orders)
    base["unit_price"] = np.round(rng.lognormal(mean=3.25, sigma=.48, size=orders), 2)
    base["discount_rate"] = rng.choice([0, .05, .10, .15, .20, .25], orders, p=[.28, .18, .22, .15, .10, .07])
    base = base.merge(customer, on="customer_id", how="left")
    base["gross_value"] = np.round(base["quantity"] * base["unit_price"], 2)
    base["net_value"] = np.round(base["gross_value"] * (1 - base["discount_rate"]), 2)
    return base.sort_values(["order_date", "order_id"])


if __name__ == "__main__":
    OUT.parent.mkdir(exist_ok=True)
    df = build_dataset()
    df.to_csv(OUT, index=False)
    print(f"Wrote {len(df):,} orders to {OUT}")
