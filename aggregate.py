
# ISM2411 Lab 15 - Aggregate & Chart - Capstone Warm-up
# Name: Sophia Iparraguirre

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned sales data
df = pd.read_csv("data/clean_sales.csv")
df["order_date"] = pd.to_datetime(df["order_date"])

# ==================================================
# Q1: Revenue by Region
# Business Question: Which region generates the most revenue?
# ==================================================

revenue_by_region = df.groupby("region")["revenue"].sum().reset_index()
revenue_by_region = revenue_by_region.sort_values(
    by="revenue", ascending=False
)

print("\nQ1: Revenue by Region")
print(revenue_by_region)

# Seaborn barplot creates the same comparison with less chart code
plt.figure(figsize=(8, 5))
sns.barplot(data=revenue_by_region, x="region", y="revenue",
            color="steelblue")

plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.show()

# Top region and its revenue
top_region = revenue_by_region.iloc[0]
print(f"The top region is {top_region['region']} with "
      f"${top_region['revenue']:,.2f} in revenue.")

# ==================================================
# Q2: Monthly Revenue Trend
# Business Question: Which month generates the most revenue?
# ==================================================

df["month"] = df["order_date"].dt.month

monthly_revenue = df.groupby("month")["revenue"].sum()
monthly_revenue = monthly_revenue.reindex(range(1, 13), fill_value=0)

print("\nQ2: Monthly Revenue")
print(monthly_revenue)

plt.figure(figsize=(9, 5))
plt.plot(monthly_revenue.index, monthly_revenue.values,
         marker="o", color="darkgreen")

plt.xticks(range(1, 13))
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")
plt.show()

peak_month = monthly_revenue.idxmax()
average_revenue = monthly_revenue.mean()
peak_revenue = monthly_revenue.max()
percentage_above_average = (
    (peak_revenue - average_revenue) / average_revenue
) * 100

print(f"Peak month: {peak_month}")
print(f"Peak revenue: ${peak_revenue:,.2f}")
print(f"The peak month is {percentage_above_average:.2f}% "
      f"above the average monthly revenue.")

# ==================================================
# Q3: Order Size Distribution
# Business Question: How are order sizes distributed?
# ==================================================

plt.figure(figsize=(8, 5))
plt.hist(df["revenue"], bins=20, color="skyblue",
         edgecolor="black")

plt.title("Order Size Distribution")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.show()

median_order = df["revenue"].median()
mean_order = df["revenue"].mean()
skewness = df["revenue"].skew()

print("\nQ3: Order Size Distribution")
print(f"Median order size: ${median_order:.2f}")
print(f"Mean order size: ${mean_order:.2f}")
print(f"Skewness: {skewness:.2f}")

if skewness > 0.5:
    print("The distribution is right-skewed. A few large orders "
          "pull the mean upward, so the median better represents "
          "a typical order.")
elif skewness < -0.5:
    print("The distribution is left-skewed. A few small orders "
          "pull the mean downward, so the median better represents "
          "a typical order.")
else:
    print("The distribution is approximately symmetric. The mean "
          "and median are both useful measures of a typical order.")

# ==================================================
# Q4: Revenue by Product Category
# Business Question: Which product category generates the most revenue?
# A bar chart is appropriate because it compares revenue across categories.
# ==================================================

revenue_by_category = (
    df.groupby("product_category")["revenue"]
    .sum()
    .reset_index()
    .sort_values(by="revenue", ascending=False)
)

print("\nQ4: Revenue by Product Category")
print(revenue_by_category)

plt.figure(figsize=(9, 5))
plt.bar(revenue_by_category["product_category"],
        revenue_by_category["revenue"],
        color="coral")

plt.title("Total Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Total Revenue ($)")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.show()

# ==================================================
# Q5: Seaborn Version
# Q1 uses Seaborn instead of Matplotlib.
# Seaborn requires less code to create an attractive bar chart
# and automatically handles some chart formatting.
# ==================================================

# ==================================================
# Q6: Multiple Aggregations
# Business Question: Which region has the most orders and
# which has the highest average order value?
# ==================================================

region_summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("order_id", "count")
).reset_index()

region_summary["average_order_value"] = (
    region_summary["total_revenue"] / region_summary["order_count"]
)

print("\nQ6: Revenue and Order Count by Region")
print(region_summary)

most_orders = region_summary.loc[
    region_summary["order_count"].idxmax()
]

highest_average = region_summary.loc[
    region_summary["average_order_value"].idxmax()
]

# The region with the most orders is different from the region
# with the highest average order value only if the data shows that.
print(f"The region with the most orders is {most_orders['region']} "
      f"with {most_orders['order_count']} orders.")

print(f"The region with the highest average order value is "
      f"{highest_average['region']} with "
      f"${highest_average['average_order_value']:.2f}.")

# ==================================================
# Q7: Notebook Tidy-Up
# This Python file uses section comment blocks before each chart.
# ==================================================

# ==================================================
# REFLECTION
# ==================================================

# 1. The charts use clear titles, axis labels, and appropriate
# chart types to make the main findings easier to understand.
# The titles and labels help someone understand what is being compared.

# 2. Findings with numbers and context:
# Q1: The top region generated the highest total revenue.
# Q2: The peak month generated the highest monthly revenue and
# was above the average monthly revenue.
# Q3: The mean and median show the typical order size and
# help explain the distribution of order values.
# Exact findings are printed above when the program runs.

# 3. The most difficult part was learning how to group and
# aggregate the data and create charts. Understanding how to
# calculate percentages and interpret the results also took practice.
# This lab helped me prepare for the capstone.