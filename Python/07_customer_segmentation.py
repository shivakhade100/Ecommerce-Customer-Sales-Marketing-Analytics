
# Import pandas for data analysis
import pandas as pd

# Import matplotlib for visualization
import matplotlib.pyplot as plt

# Import Path to locate datasets
from pathlib import Path

# Define project and dataset folder
project_path = Path(
    r"D:\Ecommerce_Customer_Sales_Marketing_Analytics"
)
dataset_path = project_path / "dataset"

# Load customer and order datasets
customers = pd.read_csv(dataset_path / "CUSTOMERS.csv")
orders = pd.read_csv(dataset_path / "ORDERS.csv")

# Calculate total orders and revenue for each customer
customer_revenue = (
    orders.groupby("CUSTOMER_ID")
    .agg(
        TOTAL_ORDERS=("ORDER_ID", "nunique"),
        TOTAL_REVENUE=("TOTAL_AMOUNT", "sum")
    )
    .reset_index()
)

# Assign a customer segment based on historical revenue
def assign_segment(revenue):

    # Customers spending 2 lakh or more are high value
    if revenue >= 200000:
        return "HIGH VALUE"

    # Customers spending 1 lakh or more are medium value
    elif revenue >= 100000:
        return "MEDIUM VALUE"

    # Remaining customers are low value
    else:
        return "LOW VALUE"


# Apply the segmentation function
customer_revenue["CUSTOMER_SEGMENT"] = (
    customer_revenue["TOTAL_REVENUE"]
    .apply(assign_segment)
)

# Calculate customer and revenue metrics by segment
segment_analysis = (
    customer_revenue.groupby("CUSTOMER_SEGMENT")
    .agg(
        TOTAL_CUSTOMERS=("CUSTOMER_ID", "nunique"),
        TOTAL_ORDERS=("TOTAL_ORDERS", "sum"),
        SEGMENT_REVENUE=("TOTAL_REVENUE", "sum")
    )
    .reset_index()
)

# Calculate revenue contribution percentage
total_revenue = segment_analysis["SEGMENT_REVENUE"].sum()

segment_analysis["REVENUE_CONTRIBUTION"] = (
    segment_analysis["SEGMENT_REVENUE"]
    / total_revenue
) * 100

# Calculate percentage of customers in each segment
total_customers = segment_analysis["TOTAL_CUSTOMERS"].sum()

segment_analysis["CUSTOMER_PERCENTAGE"] = (
    segment_analysis["TOTAL_CUSTOMERS"]
    / total_customers
) * 100

# Sort segments by revenue
segment_analysis = segment_analysis.sort_values(
    by="SEGMENT_REVENUE",
    ascending=False
)

# Display the segment analysis
print("\n========== CUSTOMER SEGMENTATION ANALYSIS ==========\n")

print(
    segment_analysis.to_string(
        index=False,
        formatters={
            "SEGMENT_REVENUE": "{:,.2f}".format,
            "REVENUE_CONTRIBUTION": "{:.2f}%".format,
            "CUSTOMER_PERCENTAGE": "{:.2f}%".format
        }
    )
)

# Display the highest revenue segment
print("\nHIGHEST REVENUE CUSTOMER SEGMENT:")
print(segment_analysis.iloc[0]["CUSTOMER_SEGMENT"])

# Plot revenue by customer segment
plt.figure(figsize=(8, 5))

plt.bar(
    segment_analysis["CUSTOMER_SEGMENT"],
    segment_analysis["SEGMENT_REVENUE"]
)

plt.title("Revenue by Customer Segment")
plt.xlabel("Customer Segment")
plt.ylabel("Revenue (INR)")
plt.tight_layout()

plt.show()
