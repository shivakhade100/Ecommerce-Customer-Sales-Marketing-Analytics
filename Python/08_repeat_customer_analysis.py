
# Import pandas for data analysis
import pandas as pd

# Import matplotlib for visualization
import matplotlib.pyplot as plt

# Import Path to locate the dataset
from pathlib import Path

# Define project and dataset folders
project_path = Path(
    r"D:\Ecommerce_Customer_Sales_Marketing_Analytics"
)
dataset_path = project_path / "dataset"

# Load orders dataset
orders = pd.read_csv(dataset_path / "ORDERS.csv")

# Calculate orders and revenue for each customer
customer_orders = (
    orders.groupby("CUSTOMER_ID")
    .agg(
        TOTAL_ORDERS=("ORDER_ID", "nunique"),
        TOTAL_REVENUE=("TOTAL_AMOUNT", "sum")
    )
    .reset_index()
)

# Classify customers based on their order count
customer_orders["CUSTOMER_TYPE"] = customer_orders[
    "TOTAL_ORDERS"
].apply(
    lambda count: (
        "Repeat Customer" if count > 1
        else "One-Time Customer"
    )
)

# Summarize customers by purchase type
repeat_analysis = (
    customer_orders.groupby("CUSTOMER_TYPE")
    .agg(
        TOTAL_CUSTOMERS=("CUSTOMER_ID", "nunique"),
        TOTAL_ORDERS=("TOTAL_ORDERS", "sum"),
        TOTAL_REVENUE=("TOTAL_REVENUE", "sum")
    )
    .reset_index()
)

# Calculate customer percentage
total_customers = repeat_analysis["TOTAL_CUSTOMERS"].sum()

repeat_analysis["CUSTOMER_PERCENTAGE"] = (
    repeat_analysis["TOTAL_CUSTOMERS"]
    / total_customers
) * 100

# Calculate revenue contribution
total_revenue = repeat_analysis["TOTAL_REVENUE"].sum()

repeat_analysis["REVENUE_CONTRIBUTION"] = (
    repeat_analysis["TOTAL_REVENUE"]
    / total_revenue
) * 100

# Display the results
print("\n========== REPEAT VS ONE-TIME CUSTOMER ANALYSIS ==========\n")

print(
    repeat_analysis.to_string(
        index=False,
        formatters={
            "TOTAL_REVENUE": "{:,.2f}".format,
            "CUSTOMER_PERCENTAGE": "{:.2f}%".format,
            "REVENUE_CONTRIBUTION": "{:.2f}%".format
        }
    )
)

# Calculate repeat customer rate
repeat_customer_rate = (
    customer_orders["TOTAL_ORDERS"].gt(1).mean()
) * 100

print("\nREPEAT CUSTOMER RATE:")
print(f"{repeat_customer_rate:.2f}%")

# Plot customer distribution
plt.figure(figsize=(7, 5))

plt.pie(
    repeat_analysis["TOTAL_CUSTOMERS"],
    labels=repeat_analysis["CUSTOMER_TYPE"],
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Repeat vs One-Time Customer Distribution")
plt.tight_layout()

plt.show()
