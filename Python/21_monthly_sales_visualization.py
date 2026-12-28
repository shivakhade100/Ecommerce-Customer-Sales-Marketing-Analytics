
# ==========================================================
# STEP 21: MONTHLY SALES TREND VISUALIZATION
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

# Create visualization folder if it does not exist
os.makedirs(OUTPUT_DIR, exist_ok=True)

# 3. Load orders dataset
orders = pd.read_csv(
    os.path.join(DATASET_DIR, "ORDERS.csv")
)

print("Orders dataset loaded successfully!")
print("Total records:", len(orders))

# 4. Convert ORDER_DATE into datetime
# Dataset date format is DD-MM-YYYY
orders["ORDER_DATE"] = pd.to_datetime(
    orders["ORDER_DATE"],
    format="%d-%m-%Y"
)

# 5. Extract year and month from order date
orders["MONTH"] = orders["ORDER_DATE"].dt.to_period("M")

# 6. Calculate monthly revenue
monthly_sales = (
    orders.groupby("MONTH")["TOTAL_AMOUNT"]
    .sum()
    .reset_index()
)

# Convert monthly period into datetime
monthly_sales["MONTH"] = (
    monthly_sales["MONTH"].dt.to_timestamp()
)

# 7. Convert revenue into crore
# 1 crore = 10,000,000 rupees
monthly_sales["REVENUE_CRORE"] = (
    monthly_sales["TOTAL_AMOUNT"] / 10000000
)

# 8. Set visualization theme
sns.set_theme(style="whitegrid")

# 9. Create line chart
plt.figure(figsize=(15, 7))

sns.lineplot(
    data=monthly_sales,
    x="MONTH",
    y="REVENUE_CRORE",
    marker="o",
    linewidth=2.5
)

# 10. Add chart title and labels
plt.title(
    "Monthly Revenue Trend (2024–2026)",
    fontsize=18,
    fontweight="bold"
)

plt.xlabel("Month", fontsize=12)
plt.ylabel("Revenue (₹ Crore)", fontsize=12)

# Rotate month labels
plt.xticks(rotation=45)

# Add chart grid
plt.grid(axis="y", linestyle="--", alpha=0.5)

# Adjust chart layout
plt.tight_layout()

# 11. Save chart as PNG
chart_path = os.path.join(
    OUTPUT_DIR,
    "01_monthly_sales_trend.png"
)

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

# 12. Display chart
plt.show()

# 13. Print monthly sales summary
highest_month = monthly_sales.loc[
    monthly_sales["TOTAL_AMOUNT"].idxmax()
]

print("\n========== MONTHLY SALES VISUALIZATION ==========")

print("Total Months Analyzed:", len(monthly_sales))

print(
    "Highest Revenue Month:",
    highest_month["MONTH"].strftime("%B %Y")
)

print(
    "Highest Monthly Revenue: ₹",
    round(highest_month["TOTAL_AMOUNT"], 2)
)

print(
    "Highest Monthly Revenue (Crore):",
    round(highest_month["REVENUE_CRORE"], 2)
)

print("\nChart saved successfully!")
print("File Location:", chart_path)

print("\nEND OF MONTHLY SALES VISUALIZATION")
