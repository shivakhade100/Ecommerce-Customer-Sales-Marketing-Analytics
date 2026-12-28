
# ==========================================================
# STEP 25: CUSTOMER SEGMENTATION VISUALIZATION
# ==========================================================

# 1. Import required libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# 2. Define project paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATASET_DIR = os.path.join(BASE_DIR, "dataset")
OUTPUT_DIR = os.path.join(BASE_DIR, "visualizations")

# Create output folder
os.makedirs(OUTPUT_DIR, exist_ok=True)

# 3. Load customer and orders datasets
customers = pd.read_csv(
    os.path.join(DATASET_DIR, "CUSTOMERS.csv")
)

orders = pd.read_csv(
    os.path.join(DATASET_DIR, "ORDERS.csv")
)

# 4. Calculate revenue for each customer
customer_revenue = (
    orders.groupby("CUSTOMER_ID")["TOTAL_AMOUNT"]
    .sum()
    .reset_index(name="CUSTOMER_REVENUE")
)

# 5. Create customer segmentation
# High Value: Revenue >= ₹2,00,000
# Medium Value: Revenue >= ₹1,00,000
# Low Value: Revenue below ₹1,00,000

customer_revenue["CUSTOMER_SEGMENT"] = customer_revenue[
    "CUSTOMER_REVENUE"
].apply(
    lambda x: "HIGH VALUE" if x >= 200000
    else "MEDIUM VALUE" if x >= 100000
    else "LOW VALUE"
)

# 6. Summarize customer segments
segment_summary = (
    customer_revenue.groupby("CUSTOMER_SEGMENT")
    .agg(
        TOTAL_CUSTOMERS=("CUSTOMER_ID", "count"),
        TOTAL_REVENUE=("CUSTOMER_REVENUE", "sum")
    )
    .reset_index()
)

# 7. Calculate customer percentage and revenue percentage
total_customers = segment_summary["TOTAL_CUSTOMERS"].sum()
total_revenue = segment_summary["TOTAL_REVENUE"].sum()

segment_summary["CUSTOMER_PERCENTAGE"] = (
    segment_summary["TOTAL_CUSTOMERS"] / total_customers
) * 100

segment_summary["REVENUE_PERCENTAGE"] = (
    segment_summary["TOTAL_REVENUE"] / total_revenue
) * 100

# 8. Set visualization theme
sns.set_theme(style="whitegrid")

# ==========================================================
# CHART 1: CUSTOMER DISTRIBUTION DONUT CHART
# ==========================================================

plt.figure(figsize=(9, 7))

plt.pie(
    segment_summary["TOTAL_CUSTOMERS"],
    labels=segment_summary["CUSTOMER_SEGMENT"],
    autopct="%1.1f%%",
    startangle=90,
    wedgeprops={"width": 0.4}
)

plt.title(
    "Customer Distribution by Segment",
    fontsize=17,
    fontweight="bold"
)

plt.tight_layout()

# Save donut chart
donut_path = os.path.join(
    OUTPUT_DIR,
    "05_customer_segment_distribution.png"
)

plt.savefig(donut_path, dpi=300, bbox_inches="tight")
plt.show()

# ==========================================================
# CHART 2: REVENUE CONTRIBUTION BAR CHART
# ==========================================================

plt.figure(figsize=(10, 6))

ax = sns.barplot(
    data=segment_summary,
    x="CUSTOMER_SEGMENT",
    y="REVENUE_PERCENTAGE"
)

plt.title(
    "Revenue Contribution by Customer Segment",
    fontsize=17,
    fontweight="bold"
)

plt.xlabel("Customer Segment")
plt.ylabel("Revenue Contribution (%)")

# Add percentage labels above bars
for container in ax.containers:
    ax.bar_label(
        container,
        fmt="%.2f%%",
        padding=4
    )

plt.tight_layout()

# Save revenue chart
revenue_path = os.path.join(
    OUTPUT_DIR,
    "06_customer_segment_revenue.png"
)

plt.savefig(revenue_path, dpi=300, bbox_inches="tight")
plt.show()

# ==========================================================
# PRINT CUSTOMER SEGMENT SUMMARY
# ==========================================================

print("\n========== CUSTOMER SEGMENTATION SUMMARY ==========")

print(segment_summary.to_string(index=False))

print("\nTotal Purchasing Customers:", total_customers)

print("\nCharts saved successfully!")
print("Customer Distribution:", donut_path)
print("Revenue Contribution:", revenue_path)

print("\nEND OF CUSTOMER SEGMENTATION VISUALIZATION")
