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

# Exercise 3
# The distribution is strongly right-skewed (mean of $409.32 is higher than the
# median of $144.99), meaning a business analyst should use the median to represent a typical order
# because a few very large orders pull the mean upward.
mean_order = df["revenue"].mean()
median_order = df["revenue"].median()
print(f"Mean order size: ${mean_order:,.2f}")
print(f"Median order size: ${median_order:,.2f}")

plt.figure(figsize=(9, 5))
plt.hist(df["revenue"], bins=20, color="#4c72b0", edgecolor="black")
plt.title("Order Size Distribution (Revenue per Order)")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png", dpi=150, bbox_inches="tight")
plt.show()

# Exercise 4
# Business Question: Which product categories drive the most total revenue?
rev_by_cat = (
    df.groupby("product_category")["revenue"].sum().reset_index().sort_values("revenue", ascending=True)
)
plt.figure(figsize=(9, 5))
plt.barh(rev_by_cat["product_category"], rev_by_cat["revenue"], color="#55a868")
plt.title("Total Revenue by Product Category")
plt.xlabel("Total Revenue ($)")
plt.ylabel("Product Category")
plt.tight_layout()
plt.savefig("charts/q4_custom.png", dpi=150, bbox_inches="tight")
plt.show()
# Justification: A horizontal bar chart is best because there are 8 text category names 
# making horizontal labels much easier to read and compare.