
# ==========================================================
# STEP 23: SALES CHANNEL REVENUE VISUALIZATION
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

# Create visualization folder if missing
os.makedirs(OUTPUT_DIR, exist_ok=True)

# 3. Load orders dataset
orders = pd.read_csv(
    os.path.join(DATASET_DIR, "ORDERS.csv")
)

# 4. Group revenue by order channel
channel_sales = (
    orders.groupby("ORDER_CHANNEL")["TOTAL_AMOUNT"]
    .sum()
    .reset_index()
)

# 5. Calculate revenue in crore
channel_sales["REVENUE_CRORE"] = (
    channel_sales["TOTAL_AMOUNT"] / 10000000
)

# 6. Calculate revenue contribution percentage
total_revenue = channel_sales["TOTAL_AMOUNT"].sum()

channel_sales["REVENUE_PERCENTAGE"] = (
    channel_sales["TOTAL_AMOUNT"] / total_revenue
) * 100

# 7. Sort channels by revenue
channel_sales = channel_sales.sort_values(
    by="TOTAL_AMOUNT",
    ascending=False
)

# 8. Set visualization theme
sns.set_theme(style="whitegrid")

# 9. Create bar chart
plt.figure(figsize=(11, 7))

ax = sns.barplot(
    data=channel_sales,
    x="ORDER_CHANNEL",
    y="REVENUE_CRORE"
)

# 10. Add title and labels
plt.title(
    "Revenue Contribution by Sales Channel",
    fontsize=18,
    fontweight="bold"
)

plt.xlabel("Sales Channel", fontsize=12)
plt.ylabel("Revenue (₹ Crore)", fontsize=12)

# 11. Add revenue labels above bars
for container in ax.containers:
    ax.bar_label(
        container,
        fmt="%.2f",
        padding=4
    )

# Adjust chart layout
plt.tight_layout()

# 12. Save visualization
chart_path = os.path.join(
    OUTPUT_DIR,
    "03_sales_channel_revenue.png"
)

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

# Display chart
plt.show()

# 13. Print channel performance
print("\n========== SALES CHANNEL PERFORMANCE ==========")

print(
    channel_sales[
        ["ORDER_CHANNEL", "TOTAL_AMOUNT",
         "REVENUE_CRORE", "REVENUE_PERCENTAGE"]
    ].to_string(index=False)
)

# 14. Identify highest revenue channel
top_channel = channel_sales.iloc[0]

print("\nHighest Revenue Channel:", top_channel["ORDER_CHANNEL"])
print("Revenue Contribution:", round(top_channel["REVENUE_PERCENTAGE"], 2), "%")

print("\nChart saved successfully!")
print("File Location:", chart_path)
