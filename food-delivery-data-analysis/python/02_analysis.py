"""Step 2: Exploratory analysis, KPIs and charts.

Run from the project root:
    python python/02_analysis.py
"""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

sns.set_theme(style="whitegrid", palette="viridis")
plt.rcParams.update({"figure.dpi": 120, "axes.titlesize": 13, "axes.titleweight": "bold"})

df = pd.read_csv("data/cleaned/food_delivery_cleaned.csv", parse_dates=["order_date"])
delivered = df[df["order_status"] == "Delivered"].copy()


def save(name):
    plt.tight_layout()
    plt.savefig(f"images/{name}.png")
    plt.close()


# ---------- KPIs ----------
kpis = {
    "Total orders": len(df),
    "Delivered orders": len(delivered),
    "Total revenue (INR)": round(delivered["revenue"].sum()),
    "Avg order value (INR)": round(delivered["net_order_value"].mean(), 1),
    "Avg delivery time (min)": round(delivered["delivery_time_min"].mean(), 1),
    "Avg rating": round(delivered["customer_rating"].mean(), 2),
    "Cancellation rate %": round((df["order_status"] == "Cancelled").mean() * 100, 1),
    "Refund rate %": round((df["order_status"] == "Refunded").mean() * 100, 1),
}
print("=== KPIs ===")
for k, v in kpis.items():
    print(f"{k}: {v}")

# ---------- 1. Revenue by city ----------
city_rev = delivered.groupby("city")["revenue"].sum().sort_values(ascending=False)
print("\n=== Revenue by city ===\n", city_rev.round(0))
plt.figure(figsize=(8, 4.5))
sns.barplot(x=city_rev.values / 1e5, y=city_rev.index, hue=city_rev.index, legend=False)
plt.title("Revenue by City")
plt.xlabel("Revenue (INR lakh)")
plt.ylabel("")
save("01_revenue_by_city")

# ---------- 2. Revenue by cuisine ----------
cuisine = delivered.groupby("cuisine").agg(orders=("order_id", "count"), revenue=("revenue", "sum"),
                                           aov=("net_order_value", "mean")).sort_values("revenue", ascending=False)
print("\n=== Cuisine ===\n", cuisine.round(1))
plt.figure(figsize=(8, 4.5))
sns.barplot(x=cuisine["revenue"] / 1e5, y=cuisine.index, hue=cuisine.index, legend=False)
plt.title("Revenue by Cuisine")
plt.xlabel("Revenue (INR lakh)")
plt.ylabel("")
save("02_revenue_by_cuisine")

# ---------- 3. Orders by hour ----------
hourly = df.groupby("order_hour")["order_id"].count()
print("\n=== Peak hours ===\n", hourly.sort_values(ascending=False).head(4))
plt.figure(figsize=(9, 4.5))
sns.lineplot(x=hourly.index, y=hourly.values, marker="o", color="#2a788e")
plt.fill_between(hourly.index, hourly.values, alpha=0.15, color="#2a788e")
plt.title("Orders by Hour of Day")
plt.xlabel("Hour (24h)")
plt.ylabel("Orders")
plt.xticks(range(8, 24))
save("03_orders_by_hour")

# ---------- 4. Monthly revenue trend ----------
monthly = delivered.groupby("month")["revenue"].sum()
plt.figure(figsize=(9, 4.5))
sns.lineplot(x=monthly.index, y=monthly.values / 1e5, marker="o", color="#440154")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue (INR lakh)")
plt.xticks(rotation=45)
save("04_monthly_revenue")

# ---------- 5. Day of week x hour heatmap ----------
order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
heat = df.pivot_table(index="day_of_week", columns="order_hour", values="order_id", aggfunc="count").reindex(order)
plt.figure(figsize=(11, 4.5))
sns.heatmap(heat, cmap="viridis", cbar_kws={"label": "Orders"})
plt.title("Order Demand: Day of Week x Hour")
plt.xlabel("Hour")
plt.ylabel("")
save("05_demand_heatmap")

# ---------- 6. Delivery time drivers ----------
rain = delivered.groupby("is_raining")["delivery_time_min"].mean()
peak = delivered.assign(peak=delivered["order_hour"].isin([13, 20, 21])).groupby("peak")["delivery_time_min"].mean()
print("\n=== Delivery time: rain ===\n", rain.round(1))
print("=== Delivery time: peak hour (13, 20, 21) ===\n", peak.round(1))
corr = delivered[["distance_km", "prep_time_min", "delivery_time_min"]].corr().round(2)
print("=== Correlation ===\n", corr)

fig, ax = plt.subplots(1, 2, figsize=(11, 4.5))
sns.scatterplot(data=delivered.sample(1500, random_state=1), x="distance_km", y="delivery_time_min",
                hue="is_raining", alpha=0.5, ax=ax[0])
ax[0].set_title("Delivery Time vs Distance")
ax[0].set_xlabel("Distance (km)")
ax[0].set_ylabel("Delivery time (min)")
sns.boxplot(data=delivered, x="time_of_day", y="delivery_time_min",
            order=["Morning", "Lunch", "Evening", "Dinner"], hue="time_of_day", legend=False, ax=ax[1])
ax[1].set_title("Delivery Time by Time of Day")
ax[1].set_xlabel("")
ax[1].set_ylabel("")
save("06_delivery_time_drivers")

# ---------- 7. Delivery speed vs rating ----------
rate = delivered.groupby("delivery_speed", observed=True)["customer_rating"].mean()
print("\n=== Rating by delivery speed ===\n", rate.round(2))
plt.figure(figsize=(7, 4.5))
sns.barplot(x=rate.index, y=rate.values, hue=rate.index, legend=False)
plt.ylim(0, 5)
plt.title("Average Rating by Delivery Speed")
plt.xlabel("")
plt.ylabel("Avg rating")
save("07_rating_by_speed")

# ---------- 8. Payment mix ----------
pay = df["payment_method"].value_counts()
print("\n=== Payment mix % ===\n", (pay / pay.sum() * 100).round(1))
plt.figure(figsize=(6, 6))
plt.pie(pay.values, labels=pay.index, autopct="%1.0f%%", startangle=90,
        colors=sns.color_palette("viridis", len(pay)), wedgeprops={"edgecolor": "white"})
plt.title("Payment Method Mix")
save("08_payment_mix")

# ---------- 9. Cancellation / refund by city ----------
status = pd.crosstab(df["city"], df["order_status"], normalize="index") * 100
print("\n=== Status % by city ===\n", status.round(1))
status[["Cancelled", "Refunded"]].sort_values("Cancelled", ascending=False).plot(
    kind="bar", stacked=True, figsize=(8, 4.5), color=["#fde725", "#35b779"])
plt.title("Cancellation & Refund Rate by City")
plt.ylabel("% of orders")
plt.xlabel("")
plt.xticks(rotation=0)
save("09_cancel_refund_by_city")

# ---------- 10. Customer segments (NumPy percentile based) ----------
cust = delivered.groupby("customer_id").agg(orders=("order_id", "count"), spend=("revenue", "sum"))
cut = np.percentile(cust["spend"], 80)
top = cust[cust["spend"] >= cut]
share = top["spend"].sum() / cust["spend"].sum() * 100
print(f"\n=== Top 20% customers ({len(top)}) contribute {share:.1f}% of revenue ===")
print(f"Repeat customers (2+ orders): {(cust['orders'] >= 2).mean() * 100:.1f}%")

# ---------- Save summary tables ----------
city_rev.round(0).to_csv("data/cleaned/summary_revenue_by_city.csv")
cuisine.round(1).to_csv("data/cleaned/summary_cuisine.csv")
pd.Series(kpis).to_csv("data/cleaned/summary_kpis.csv", header=["value"])
print("\nCharts saved in images/")
