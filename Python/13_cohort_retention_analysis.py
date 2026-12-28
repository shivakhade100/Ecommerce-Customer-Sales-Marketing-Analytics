
# Import pandas for data analysis
import pandas as pd

# Import Path to locate datasets
from pathlib import Path

# Import matplotlib for visualization
import matplotlib.pyplot as plt

# Define project and dataset folder
project_path = Path(
    r"D:\Ecommerce_Customer_Sales_Marketing_Analytics"
)
dataset_path = project_path / "dataset"

# Load orders dataset
orders = pd.read_csv(dataset_path / "ORDERS.csv")

# Convert order date to datetime
orders["ORDER_DATE"] = pd.to_datetime(
    orders["ORDER_DATE"],
    errors="coerce"
)

# Remove rows with invalid order dates
orders = orders.dropna(subset=["ORDER_DATE"]).copy()

# Extract the month of each purchase
orders["ORDER_MONTH"] = (
    orders["ORDER_DATE"].dt.to_period("M")
)

# Find the first purchase month for each customer
first_purchase = (
    orders.groupby("CUSTOMER_ID")["ORDER_MONTH"]
    .min()
    .reset_index()
)

# Rename the first purchase month as cohort month
first_purchase = first_purchase.rename(
    columns={"ORDER_MONTH": "COHORT_MONTH"}
)

# Add cohort month to every order
cohort_data = orders.merge(
    first_purchase,
    on="CUSTOMER_ID",
    how="left"
)

# Calculate the number of months since customer acquisition
cohort_data["MONTH_NUMBER"] = (
    (cohort_data["ORDER_MONTH"].dt.year
     - cohort_data["COHORT_MONTH"].dt.year) * 12
    +
    (cohort_data["ORDER_MONTH"].dt.month
     - cohort_data["COHORT_MONTH"].dt.month)
)

# Count unique active customers in each cohort and month
cohort_counts = (
    cohort_data.groupby(
        ["COHORT_MONTH", "MONTH_NUMBER"]
    )["CUSTOMER_ID"]
    .nunique()
    .reset_index(name="ACTIVE_CUSTOMERS")
)

# Calculate the original cohort size
cohort_sizes = (
    first_purchase.groupby("COHORT_MONTH")
    ["CUSTOMER_ID"]
    .nunique()
    .reset_index(name="COHORT_CUSTOMERS")
)

# Join cohort size with monthly active customer counts
cohort_counts = cohort_counts.merge(
    cohort_sizes,
    on="COHORT_MONTH",
    how="left"
)

# Calculate monthly customer retention percentage
cohort_counts["RETENTION_PERCENTAGE"] = (
    cohort_counts["ACTIVE_CUSTOMERS"]
    / cohort_counts["COHORT_CUSTOMERS"]
) * 100

# Create a retention matrix
retention_matrix = cohort_counts.pivot(
    index="COHORT_MONTH",
    columns="MONTH_NUMBER",
    values="RETENTION_PERCENTAGE"
)

# Display retention matrix
print("\n========== CUSTOMER COHORT RETENTION MATRIX ==========\n")

print(
    retention_matrix.round(2).to_string()
)

# Display cohort sizes
print("\n========== COHORT CUSTOMER COUNTS ==========\n")

print(cohort_sizes.to_string(index=False))

# Visualize retention matrix as a heatmap
plt.figure(figsize=(14, 8))

plt.imshow(
    retention_matrix,
    aspect="auto",
    cmap="YlGnBu",
    vmin=0,
    vmax=100
)

plt.colorbar(label="Retention Percentage")

plt.title("E-Commerce Customer Cohort Retention")
plt.xlabel("Months Since First Purchase")
plt.ylabel("Customer Cohort")

# Add month labels to horizontal axis
plt.xticks(
    range(len(retention_matrix.columns)),
    retention_matrix.columns
)

# Add cohort month labels to vertical axis
plt.yticks(
    range(len(retention_matrix.index)),
    retention_matrix.index.astype(str)
)

plt.tight_layout()
plt.show()
