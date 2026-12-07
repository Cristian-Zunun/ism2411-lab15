import pandas as pd 
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/clean_sales.csv", parse_dates = ["order_date"])

# Exercise 1 
rev_by_region = (
    df.groupby("region")["revenue"].sum().reset_index().sort_values("revenue", ascending=False)
)
print(rev_by_region)

# Exercise 2
df["month"] = df["order_date"].dt.month
monthly_rev = df.groupby("month")["revenue"].sum().reset_index()

avg_monthly = monthly_rev["revenue"].mean()
peak_month = monthly_rev.loc[monthly_rev["revenue"].idxmax()]
pct_above_avg = (peak_month["revenue"] - avg_monthly) / avg_monthly * 100
print(f"Average monthly revenue: ${avg_monthly:,.2f}")
print(f"Peak month: Month {int(peak_month['month'])} (${peak_month['revenue']:,.2f}, {pct_above_avg:.1f}% above average)")

plt.figure(figsize=(10, 5))
plt.plot(monthly_rev["month"], monthly_rev["revenue"], marker="o", linewidth=2, color="#2b5c8f")
plt.xticks(range(1, 13))
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.grid(axis="y", linestyle="--", alpha=0.6)
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png", dpi=150, bbox_inches="tight")
plt.show()

