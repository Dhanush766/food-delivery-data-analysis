"""Step 1: Clean the raw food delivery data.

Run from the project root:
    python python/01_clean_data.py
"""
import numpy as np
import pandas as pd

RAW = "data/raw/food_delivery_orders.csv"
OUT = "data/cleaned/food_delivery_cleaned.csv"

df = pd.read_csv(RAW)
log = {"rows_raw": len(df)}

# 1. Remove duplicate rows
df = df.drop_duplicates().reset_index(drop=True)
log["rows_after_dedup"] = len(df)

# 2. Standardise text columns
df["city"] = df["city"].str.strip().str.title()
pay_map = {
    "upi": "UPI",
    "creditcard": "Credit Card",
    "credit card": "Credit Card",
    "debit card": "Debit Card",
    "cash on delivery": "Cash on Delivery",
    "wallet": "Wallet",
}
df["payment_method"] = (
    df["payment_method"].str.strip().str.lower().map(pay_map)
)

# 3. Fix invalid delivery times (<= 0 or > 180 min) -> treat as missing
bad = (df["delivery_time_min"] <= 0) | (df["delivery_time_min"] > 180)
log["invalid_delivery_times"] = int(bad.sum())
df.loc[bad, "delivery_time_min"] = np.nan

# 4. Impute missing numeric values with the median of the same cuisine/city group
for col in ["order_value", "distance_km"]:
    log[f"missing_{col}"] = int(df[col].isna().sum())
    df[col] = df[col].fillna(df.groupby(["city", "cuisine"])[col].transform("median"))

# 5. Date / time features
df["order_date"] = pd.to_datetime(df["order_date"])
df["order_hour"] = df["order_time"].str[:2].astype(int)
df["month"] = df["order_date"].dt.to_period("M").astype(str)
df["day_of_week"] = df["order_date"].dt.day_name()
df["is_weekend"] = df["order_date"].dt.dayofweek >= 5

# 6. Business columns
df["net_order_value"] = (df["order_value"] - df["discount"]).round(2)
df["revenue"] = (df["net_order_value"] + df["delivery_fee"]).round(2)
df["time_of_day"] = pd.cut(
    df["order_hour"],
    bins=[-1, 10, 15, 18, 23],
    labels=["Morning", "Lunch", "Evening", "Dinner"],
)
df["delivery_speed"] = pd.cut(
    df["delivery_time_min"],
    bins=[0, 30, 45, 180],
    labels=["Fast (<=30)", "Normal (31-45)", "Slow (>45)"],
)

df.to_csv(OUT, index=False)
log["rows_clean"] = len(df)

print("Cleaning summary")
for k, v in log.items():
    print(f"  {k}: {v}")
print(f"Saved -> {OUT}")
