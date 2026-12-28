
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

# Load orders dataset
orders = pd.read_csv(dataset_path / "ORDERS.csv")

# Calculate the number of orders placed by each customer
customer_frequency = (
    orders.groupby("CUSTOMER_ID")
    .agg(
        TOTAL_ORDERS=("ORDER_ID", "nunique")
    )
    .reset_index()
)

# Create a function to classify purchase frequency
def classify_frequency(order_count):

    if order_count == 1:
        return "One-Time Buyers"

    elif order_count == 2:
        return "Two-Time Buyers"

    elif order_count <= 5:
        return "3-5 Orders"

    elif order_count <= 10:
        return "6-10 Orders"

    else:
        return "More Than 10 Orders"


# Apply purchase frequency classification
customer_frequency["PURCHASE_FREQUENCY"] = (
    customer_frequency["TOTAL_ORDERS"]
    .apply(classify_frequency)
)

# Define the correct display order for frequency groups
frequency_order = [
    "One-Time Buyers",
    "Two-Time Buyers",
    "3-5 Orders",
    "6-10 Orders",
    "More Than 10 Orders"
]

# Calculate customer count and total orders for each group
frequency_analysis = (
    customer_frequency.groupby("PURCHASE_FREQUENCY")
    .agg(
        TOTAL_CUSTOMERS=("CUSTOMER_ID", "nunique"),
        TOTAL_ORDERS_PLACED=("TOTAL_ORDERS", "sum")
    )
    .reindex(frequency_order)
    .reset_index()
)

# Calculate customer percentage
total_customers = frequency_analysis["TOTAL_CUSTOMERS"].sum()

frequency_analysis["CUSTOMER_PERCENTAGE"] = (
    frequency_analysis["TOTAL_CUSTOMERS"]
    / total_customers
) * 100

# Display purchase frequency report
print("\n========== CUSTOMER PURCHASE FREQUENCY ANALYSIS ==========\n")

print(
    frequency_analysis.to_string(
        index=False,
        formatters={
            "CUSTOMER_PERCENTAGE": "{:.2f}%".format
        }
    )
)

# Display the total number of purchasing customers
print("\nTOTAL PURCHASING CUSTOMERS:")
print(total_customers)

# Create a bar chart for purchase frequency
plt.figure(figsize=(10, 5))

plt.bar(
    frequency_analysis["PURCHASE_FREQUENCY"],
    frequency_analysis["TOTAL_CUSTOMERS"]
)

plt.title("Customer Purchase Frequency Distribution")
plt.xlabel("Purchase Frequency")
plt.ylabel("Number of Customers")
plt.xticks(rotation=25, ha="right")
plt.tight_layout()

plt.show()
