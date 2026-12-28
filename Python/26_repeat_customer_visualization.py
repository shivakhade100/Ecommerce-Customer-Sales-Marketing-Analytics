
# ==========================================================
# STEP 26: REPEAT VS ONE-TIME CUSTOMER VISUALIZATION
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

# 3. Load orders dataset
orders = pd.read_csv(
    os.path.join(DATASET_DIR, "ORDERS.csv")
)

# 4. Calculate orders and revenue per customer
customer_summary = (
    orders.groupby("CUSTOMER_ID")
    .agg(
        TOTAL_ORDERS=("ORDER_ID", "nunique"),
        TOTAL_REVENUE=("TOTAL_AMOUNT", "sum")
    )
    .reset_index()
)

# 5. Classify customers by purchase frequency
customer_summary["CUSTOMER_TYPE"] = customer_summary[
    "TOTAL_ORDERS"
].apply(
    lambda x: "Repeat Customer" if x > 1
    else "One-Time Customer"
)

# 6. Summarize repeat and one-time customers
repeat_summary = (
    customer_summary.groupby("CUSTOMER_TYPE")
    .agg(
        TOTAL_CUSTOMERS=("CUSTOMER_ID", "count"),
        TOTAL_ORDERS=("TOTAL_ORDERS", "sum"),
        TOTAL_REVENUE=("TOTAL_REVENUE", "sum")
    )
    .reset_index()
)

# 7. Calculate customer and revenue contribution
total_customers = repeat_summary["TOTAL_CUSTOMERS"].sum()
total_revenue = repeat_summary["TOTAL_REVENUE"].sum()

repeat_summary["CUSTOMER_PERCENTAGE"] = (
    repeat_summary["TOTAL_CUSTOMERS"] / total_customers
) * 100

repeat_summary["REVENUE_PERCENTAGE"] = (
    repeat_summary["TOTAL_REVENUE"] / total_revenue
) * 100

# 8. Set visualization theme
sns.set_theme(style="whitegrid")

# ==========================================================
# CHART 1: CUSTOMER DISTRIBUTION
# ==========================================================

plt.figure(figsize=(9, 7))

plt.pie(
    repeat_summary["TOTAL_CUSTOMERS"],
    labels=repeat_summary["CUSTOMER_TYPE"],
    autopct="%1.1f%%",
    startangle=90,
    wedgeprops={"width": 0.4}
)

plt.title(
    "Repeat vs One-Time Customer Distribution",
    fontsize=17,
    fontweight="bold"
)

plt.tight_layout()

# Save customer distribution chart
customer_path = os.path.join(
    OUTPUT_DIR,
    "07_repeat_customer_distribution.png"
)

plt.savefig(customer_path, dpi=300, bbox_inches="tight")
plt.show()

# ==========================================================
# CHART 2: REVENUE CONTRIBUTION
# ==========================================================

plt.figure(figsize=(9, 6))

ax = sns.barplot(
    data=repeat_summary,
    x="CUSTOMER_TYPE",
    y="REVENUE_PERCENTAGE"
)

plt.title(
    "Revenue Contribution: Repeat vs One-Time Customers",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Customer Type")
plt.ylabel("Revenue Contribution (%)")

# Add percentage labels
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
    "08_repeat_customer_revenue.png"
)

plt.savefig(revenue_path, dpi=300, bbox_inches="tight")
plt.show()

# ==========================================================
# PRINT BUSINESS SUMMARY
# ==========================================================

print("\n========== REPEAT CUSTOMER ANALYSIS ==========")

print(repeat_summary.to_string(index=False))

repeat_rate = (
    repeat_summary.loc[
        repeat_summary["CUSTOMER_TYPE"] == "Repeat Customer",
        "TOTAL_CUSTOMERS"
    ].iloc[0] / total_customers
) * 100

print("\nRepeat Customer Rate:", round(repeat_rate, 2), "%")

print("\nCharts saved successfully!")
print("Customer Distribution:", customer_path)
print("Revenue Contribution:", revenue_path)

print("\nEND OF REPEAT CUSTOMER VISUALIZATION")
