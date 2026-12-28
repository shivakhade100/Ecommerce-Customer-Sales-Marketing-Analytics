
# Import pandas for data analysis
import pandas as pd

# Import matplotlib for visualization
import matplotlib.pyplot as plt

# Import Path for dataset location
from pathlib import Path

# Define dataset directory
project_path = Path(
    r"D:\Ecommerce_Customer_Sales_Marketing_Analytics"
)
dataset_path = project_path / "dataset"

# Load orders dataset
orders = pd.read_csv(dataset_path / "ORDERS.csv")

# Group sales data by order channel
channel_sales = (
    orders.groupby("ORDER_CHANNEL")
    .agg(
        TOTAL_ORDERS=("ORDER_ID", "nunique"),
        TOTAL_REVENUE=("TOTAL_AMOUNT", "sum")
    )
    .reset_index()
)

# Calculate average order value
channel_sales["AOV"] = (
    channel_sales["TOTAL_REVENUE"]
    / channel_sales["TOTAL_ORDERS"]
)

# Calculate each channel's contribution to total revenue
total_revenue = channel_sales["TOTAL_REVENUE"].sum()

channel_sales["REVENUE_CONTRIBUTION"] = (
    channel_sales["TOTAL_REVENUE"]
    / total_revenue
) * 100

# Sort channels by revenue, highest first
channel_sales = channel_sales.sort_values(
    by="TOTAL_REVENUE",
    ascending=False
)

# Display channel sales report
print("\n========== SALES BY ORDER CHANNEL ==========\n")

print(
    channel_sales.to_string(
        index=False,
        formatters={
            "TOTAL_REVENUE": "{:,.2f}".format,
            "AOV": "{:,.2f}".format,
            "REVENUE_CONTRIBUTION": "{:.2f}%".format
        }
    )
)

# Identify the highest revenue channel
top_channel = channel_sales.iloc[0]

print("\nTOP REVENUE CHANNEL:")
print(top_channel["ORDER_CHANNEL"])

# Create revenue comparison chart
plt.figure(figsize=(9, 5))

plt.bar(
    channel_sales["ORDER_CHANNEL"],
    channel_sales["TOTAL_REVENUE"]
)

plt.title("Revenue by E-Commerce Sales Channel")
plt.xlabel("Order Channel")
plt.ylabel("Revenue (INR)")
plt.tight_layout()

# Display chart
plt.show()
