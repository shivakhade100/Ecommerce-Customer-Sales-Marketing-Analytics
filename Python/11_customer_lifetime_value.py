
# Import pandas for data analysis
import pandas as pd

# Import Path to locate the dataset
from pathlib import Path

# Define project and dataset folder
project_path = Path(
    r"D:\Ecommerce_Customer_Sales_Marketing_Analytics"
)
dataset_path = project_path / "dataset"

# Load orders dataset
orders = pd.read_csv(dataset_path / "ORDERS.csv")

# Calculate historical lifetime revenue for each customer
customer_clv = (
    orders.groupby("CUSTOMER_ID")
    .agg(
        TOTAL_ORDERS=("ORDER_ID", "nunique"),
        LIFETIME_REVENUE=("TOTAL_AMOUNT", "sum")
    )
    .reset_index()
)

# Calculate average order value for each customer
customer_clv["AOV"] = (
    customer_clv["LIFETIME_REVENUE"]
    / customer_clv["TOTAL_ORDERS"]
)

# Sort customers by lifetime revenue
customer_clv = customer_clv.sort_values(
    by="LIFETIME_REVENUE",
    ascending=False
)

# Select the top 10 customers
top_10_customers = customer_clv.head(10)

# Display top 10 customer CLV report
print("\n========== TOP 10 CUSTOMERS BY LIFETIME REVENUE ==========\n")

print(
    top_10_customers.to_string(
        index=False,
        formatters={
            "LIFETIME_REVENUE": "{:,.2f}".format,
            "AOV": "{:,.2f}".format
        }
    )
)

# Display the customer with the highest lifetime revenue
print("\nHIGHEST CUSTOMER LIFETIME VALUE:")

print(
    top_10_customers.iloc[0][
        ["CUSTOMER_ID", "LIFETIME_REVENUE", "TOTAL_ORDERS"]
    ]
)

# Calculate average historical revenue per purchasing customer
average_clv = customer_clv["LIFETIME_REVENUE"].mean()

print("\nAVERAGE HISTORICAL CUSTOMER REVENUE:")
print(f"Rs. {average_clv:,.2f}")
