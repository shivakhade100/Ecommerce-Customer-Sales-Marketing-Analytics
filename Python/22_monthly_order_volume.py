
# ==========================================================
# STEP 22: MONTHLY ORDER VOLUME VISUALIZATION
# Project: E-Commerce Customer, Sales & Marketing Analytics
# ==========================================================

# 1. Import required libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# 2. Define project folder paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATASET_DIR = os.path.join(BASE_DIR, "dataset")
OUTPUT_DIR = os.path.join(BASE_DIR, "visualizations")

# Create output folder if it does not exist
os.makedirs(OUTPUT_DIR, exist_ok=True)

# 3. Load orders dataset
orders = pd.read_csv(
    os.path.join(DATASET_DIR, "ORDERS.csv")
)

print("Orders dataset loaded successfully!")
print("Total records:", len(orders))

# 4. Convert order date using DD-MM-YYYY format
orders["ORDER_DATE"] = pd.to_datetime(
    orders["ORDER_DATE"],
    format="%d-%m-%Y"
)

# 5. Extract month from order date
orders["MONTH"] = orders["ORDER_DATE"].dt.to_period("M")

# 6. Calculate monthly order volume
monthly_orders = (
    orders.groupby("MONTH")["ORDER_ID"]
    .nunique()
    .reset_index(name="TOTAL_ORDERS")
)

# Convert month period into datetime
monthly_orders["MONTH"] = (
    monthly_orders["MONTH"].dt.to_timestamp()
)

# 7. Set visualization theme
sns.set_theme(style="whitegrid")

# 8. Create bar chart
plt.figure(figsize=(15, 7))

sns.barplot(
    data=monthly_orders,
    x="MONTH",
    y="TOTAL_ORDERS"
)

# 9. Add chart title and labels
plt.title(
    "Monthly Order Volume Trend (2024–2026)",
    fontsize=18,
    fontweight="bold"
)

plt.xlabel("Month", fontsize=12)
plt.ylabel("Total Orders", fontsize=12)

# Rotate month labels for readability
plt.xticks(rotation=45)

# Add horizontal grid lines
plt.grid(axis="y", linestyle="--", alpha=0.5)

# Adjust chart spacing
plt.tight_layout()

# 10. Save chart
chart_path = os.path.join(
    OUTPUT_DIR,
    "02_monthly_order_volume.png"
)

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

# Display chart
plt.show()

# 11. Identify highest and lowest order months
highest_month = monthly_orders.loc[
    monthly_orders["TOTAL_ORDERS"].idxmax()
]

# Exclude December 2026 because it is incomplete
complete_months = monthly_orders[
    monthly_orders["MONTH"] < pd.Timestamp("2026-12-01")
]

lowest_month = complete_months.loc[
    complete_months["TOTAL_ORDERS"].idxmin()
]

# 12. Print business summary
print("\n========== MONTHLY ORDER VOLUME SUMMARY ==========")

print("Total Months Analyzed:", len(monthly_orders))

print(
    "Highest Order Month:",
    highest_month["MONTH"].strftime("%B %Y")
)

print(
    "Highest Orders:",
    int(highest_month["TOTAL_ORDERS"])
)

print(
    "Lowest Complete Month:",
    lowest_month["MONTH"].strftime("%B %Y")
)

print(
    "Lowest Complete Month Orders:",
    int(lowest_month["TOTAL_ORDERS"])
)

print("\nChart saved successfully!")
print("File Location:", chart_path)

print("\nEND OF MONTHLY ORDER VOLUME VISUALIZATION")
