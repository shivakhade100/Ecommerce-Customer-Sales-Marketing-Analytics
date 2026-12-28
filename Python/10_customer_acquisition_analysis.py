
# Import pandas for data analysis
import pandas as pd

# Import matplotlib for visualization
import matplotlib.pyplot as plt

# Import Path to locate the dataset
from pathlib import Path

# Define project and dataset folder
project_path = Path(
    r"D:\Ecommerce_Customer_Sales_Marketing_Analytics"
)
dataset_path = project_path / "dataset"

# Load customer dataset
customers = pd.read_csv(dataset_path / "CUSTOMERS.csv")

# Convert registration date into datetime format
customers["REGISTRATION_DATE"] = pd.to_datetime(
    customers["REGISTRATION_DATE"],
    errors="coerce"
)

# Remove rows where registration date is invalid
customers = customers.dropna(
    subset=["REGISTRATION_DATE"]
).copy()

# Extract registration month
customers["MONTH"] = (
    customers["REGISTRATION_DATE"]
    .dt.to_period("M")
)

# Count newly registered customers each month
monthly_acquisition = (
    customers.groupby("MONTH")
    .agg(
        NEW_CUSTOMERS=("CUSTOMER_ID", "nunique")
    )
    .reset_index()
)

# Calculate month-over-month acquisition growth
monthly_acquisition["MOM_GROWTH"] = (
    monthly_acquisition["NEW_CUSTOMERS"]
    .pct_change() * 100
)

# Convert month periods into readable strings
monthly_acquisition["MONTH"] = (
    monthly_acquisition["MONTH"].astype(str)
)

# Display monthly acquisition report
print("\n========== MONTHLY CUSTOMER ACQUISITION ==========\n")

print(
    monthly_acquisition.to_string(
        index=False,
        formatters={
            "MOM_GROWTH": lambda value: (
                "N/A" if pd.isna(value)
                else f"{value:.2f}%"
            )
        }
    )
)

# Identify the month with the highest customer acquisition
highest_month = monthly_acquisition.loc[
    monthly_acquisition["NEW_CUSTOMERS"].idxmax()
]

print("\nHIGHEST CUSTOMER ACQUISITION MONTH:")
print(highest_month)

# Plot monthly customer acquisition
plt.figure(figsize=(13, 5))

plt.plot(
    monthly_acquisition["MONTH"],
    monthly_acquisition["NEW_CUSTOMERS"],
    marker="o"
)

plt.title("Monthly Customer Acquisition Trend")
plt.xlabel("Month")
plt.ylabel("New Customers")
plt.xticks(rotation=90)
plt.tight_layout()

plt.show()
