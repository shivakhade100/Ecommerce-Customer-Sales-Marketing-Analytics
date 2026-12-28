
# ==========================================================
# STEP 27: PURCHASE FREQUENCY DISTRIBUTION VISUALIZATION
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

# 4. Calculate unique orders per customer
customer_frequency = (
    orders.groupby("CUSTOMER_ID")["ORDER_ID"]
    .nunique()
    .reset_index(name="TOTAL_ORDERS")
)

# 5. Classify customers by purchase frequency
def classify_frequency(order_count):

    # Customers with exactly one order
    if order_count == 1:
        return "One-Time Buyers"

    # Customers with exactly two orders
    elif order_count == 2:
        return "Two-Time Buyers"

    # Customers with 3 to 5 orders
    elif 3 <= order_count <= 5:
        return "3-5 Orders"

    # Customers with 6 to 10 orders
    elif 6 <= order_count <= 10:
        return "6-10 Orders"

    # Customers with more than 10 orders
    else:
        return "More Than 10 Orders"


customer_frequency["PURCHASE_FREQUENCY"] = (
    customer_frequency["TOTAL_ORDERS"].apply(classify_frequency)
)

# 6. Define correct display order for categories
frequency_order = [
    "One-Time Buyers",
    "Two-Time Buyers",
    "3-5 Orders",
    "6-10 Orders",
    "More Than 10 Orders"
]

# 7. Summarize frequency groups
frequency_summary = (
    customer_frequency.groupby("PURCHASE_FREQUENCY")
    .agg(
        TOTAL_CUSTOMERS=("CUSTOMER_ID", "count"),
        TOTAL_ORDERS=("TOTAL_ORDERS", "sum")
    )
    .reindex(frequency_order)
    .reset_index()
)

# 8. Set visualization theme
sns.set_theme(style="whitegrid")

# 9. Create horizontal bar chart
plt.figure(figsize=(12, 7))

ax = sns.barplot(
    data=frequency_summary,
    x="TOTAL_CUSTOMERS",
    y="PURCHASE_FREQUENCY",
    order=frequency_order
)

# 10. Add chart title and axis labels
plt.title(
    "Customer Purchase Frequency Distribution",
    fontsize=18,
    fontweight="bold"
)

plt.xlabel("Number of Customers", fontsize=12)
plt.ylabel("Purchase Frequency", fontsize=12)

# Add customer count labels
for container in ax.containers:
    ax.bar_label(
        container,
        fmt="%d",
        padding=4
    )

plt.tight_layout()

# 11. Save chart
chart_path = os.path.join(
    OUTPUT_DIR,
    "09_purchase_frequency_distribution.png"
)

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

# Display chart
plt.show()

# 12. Print business summary
print("\n========== PURCHASE FREQUENCY SUMMARY ==========")

print(frequency_summary.to_string(index=False))

print(
    "\nTotal Purchasing Customers:",
    frequency_summary["TOTAL_CUSTOMERS"].sum()
)

print("\nChart saved successfully!")
print("File Location:", chart_path)

print("\nEND OF PURCHASE FREQUENCY VISUALIZATION")
