# Self-reflection questions
# 1. Yes, someone looking at the charts for 10 seconds could spot the main takeaway because each one uses a clear chart type with descriptive titles and axis labels.
#he only small improvement would be making the titles even more specific to the finding (like "South Leads Total Revenue") instead of just describing the axes.
# 2. Q1: The South drove $605,454.95 in total revenue, which is 28.6% above the regional average of $470,758.98.
#    Q2: December was the peak month at $199,684.11 in revenue, which is 26.5% above the monthly average of $157,883.43.
#    Q3: Order sizes are heavily right-skewed, with a mean order of $409.32 compared to a median of $144.99.
# 3. Switching between Matplotlib and Seaborn syntax was also a bit tricky at first, you have to discover new methods for each.
import pandas as pd 
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/clean_sales.csv", parse_dates = ["order_date"])

# Exercise 1 & 5
rev_by_region = (df.groupby("region")["revenue"].sum().reset_index().sort_values("revenue", ascending=False)
)
print(rev_by_region)

plt.figure(figsize=(8, 5))
sns.barplot(data=rev_by_region, x="region", y="revenue", hue="region", palette="Blues_d", legend=False)
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=150, bbox_inches="tight")
plt.show()
# The South is the top-performing region with $605,454.95 in total revenue.
# Using sns.barplot() required less code to apply a nice color scheme and automatically styled the bars and axis labels neatly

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
# December is the peak month at $199,684.11.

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
rev_by_cat = (df.groupby("product_category")["revenue"].sum().reset_index().sort_values("revenue", ascending=True)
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
# Electronics is the top revenue-generating category at $622,376.87, then Furniture at $404,981.45, while Paper brings in the least at $123,157.69

# Exercise 6
region_summary = df.groupby("region").agg(total_revenue=("revenue", "sum"), order_count=("order_id", "count")).reset_index()

region_summary["avg_order_value"] = (region_summary["total_revenue"] / region_summary["order_count"]).round(2)

print("\nRegion Summary:")
print(region_summary.sort_values("total_revenue", ascending=False))

# Answer: The South has the most orders (1,465 orders), while the North has the highest
# average order value ($454.00 per order)