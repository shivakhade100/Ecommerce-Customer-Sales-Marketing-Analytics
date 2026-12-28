
# Import pandas for reading and analyzing datasets
import pandas as pd

# Import Path to manage project folder locations
from pathlib import Path

# Define the main project directory
project_path = Path(
    r"D:\Ecommerce_Customer_Sales_Marketing_Analytics"
)

# Define the folder containing all CSV datasets
dataset_path = project_path / "dataset"

# List of all 12 project datasets
file_names = [
    "CATEGORIES.csv",
    "CUSTOMERS.csv",
    "PRODUCTS.csv",
    "ORDERS.csv",
    "ORDER_ITEMS.csv",
    "PAYMENTS.csv",
    "MARKETING_CAMPAIGNS.csv",
    "CUSTOMER_SESSIONS.csv",
    "INVENTORY.csv",
    "PRODUCT_RETURNS.csv",
    "CUSTOMER_REVIEWS.csv",
    "SHIPPING.csv"
]

# Dictionary to store all loaded datasets
dataframes = {}

# Read each CSV file into a Pandas DataFrame
for file_name in file_names:

    file_path = dataset_path / file_name

    # Load the CSV file
    df = pd.read_csv(file_path)

    # Store the DataFrame using its filename
    dataframes[file_name.replace(".csv", "")] = df

# Display dataset overview
print("\n========== E-COMMERCE DATASET OVERVIEW ==========\n")

for name, df in dataframes.items():

    # Display the dataset name and its dimensions
    print(f"{name}: {df.shape[0]} rows, {df.shape[1]} columns")

print("\nAll datasets loaded successfully!")




# Import pandas for dataset analysis
import pandas as pd

# Import Path to access the dataset folder
from pathlib import Path

# Define project and dataset locations
project_path = Path(
    r"D:\Ecommerce_Customer_Sales_Marketing_Analytics"
)
dataset_path = project_path / "dataset"

# List all project CSV files
file_names = [
    "CATEGORIES.csv",
    "CUSTOMERS.csv",
    "PRODUCTS.csv",
    "ORDERS.csv",
    "ORDER_ITEMS.csv",
    "PAYMENTS.csv",
    "MARKETING_CAMPAIGNS.csv",
    "CUSTOMER_SESSIONS.csv",
    "INVENTORY.csv",
    "PRODUCT_RETURNS.csv",
    "CUSTOMER_REVIEWS.csv",
    "SHIPPING.csv"
]

# Load and analyze each dataset
for file_name in file_names:

    # Read CSV file
    df = pd.read_csv(dataset_path / file_name)

    print("\n" + "=" * 65)
    print(f"DATASET: {file_name}")
    print("=" * 65)

    # Display column names and their data types
    print("\nCOLUMN DATA TYPES:")
    print(df.dtypes)

    # Count missing values in every column
    print("\nMISSING VALUES:")
    print(df.isnull().sum())

    # Count duplicate records
    print("\nDUPLICATE ROWS:")
    print(df.duplicated().sum())

    # Display memory usage in KB
    memory_kb = df.memory_usage(deep=True).sum() / 1024

    print(f"\nMEMORY USAGE: {memory_kb:.2f} KB")



# Import pandas for data manipulation
import pandas as pd

# Import Path for accessing project files
from pathlib import Path

# Define dataset directory
project_path = Path(
    r"D:\Ecommerce_Customer_Sales_Marketing_Analytics"
)
dataset_path = project_path / "dataset"

# Load customer data and preserve phone numbers as strings
customers = pd.read_csv(
    dataset_path / "CUSTOMERS.csv",
    dtype={"PHONE": "string"}
)

# Load other datasets
orders = pd.read_csv(dataset_path / "ORDERS.csv")
payments = pd.read_csv(dataset_path / "PAYMENTS.csv")
campaigns = pd.read_csv(dataset_path / "MARKETING_CAMPAIGNS.csv")
sessions = pd.read_csv(dataset_path / "CUSTOMER_SESSIONS.csv")
inventory = pd.read_csv(dataset_path / "INVENTORY.csv")
returns = pd.read_csv(dataset_path / "PRODUCT_RETURNS.csv")
reviews = pd.read_csv(dataset_path / "CUSTOMER_REVIEWS.csv")
shipping = pd.read_csv(dataset_path / "SHIPPING.csv")

# Define date columns for each dataset
date_columns = {
    "CUSTOMERS": (customers, ["DATE_OF_BIRTH", "REGISTRATION_DATE"]),
    "ORDERS": (orders, ["ORDER_DATE"]),
    "PAYMENTS": (payments, ["PAYMENT_DATE"]),
    "MARKETING_CAMPAIGNS": (campaigns, ["CAMPAIGN_DATE"]),
    "CUSTOMER_SESSIONS": (sessions, ["SESSION_DATE"]),
    "INVENTORY": (inventory, ["LAST_RESTOCK_DATE"]),
    "PRODUCT_RETURNS": (returns, ["RETURN_DATE"]),
    "CUSTOMER_REVIEWS": (reviews, ["REVIEW_DATE"]),
    "SHIPPING": (shipping, ["SHIP_DATE", "DELIVERY_DATE"])
}

# Convert string date columns into datetime format
for dataset_name, (df, columns) in date_columns.items():

    for column in columns:

        # Convert dates; invalid or blank values become NaT
        df[column] = pd.to_datetime(
            df[column],
            errors="coerce"
        )

# Display converted date data types
print("\n========== DATE CONVERSION RESULTS ==========")

for dataset_name, (df, columns) in date_columns.items():

    print(f"\n{dataset_name}")

    for column in columns:
        print(f"{column}: {df[column].dtype}")

        # Count dates that could not be converted
        print(
            "Missing/invalid dates:",
            df[column].isna().sum()
        )

# Verify phone number data type
print("\nCUSTOMER PHONE DATA TYPE:")
print(customers["PHONE"].dtype)

# Verify original missing delivery dates
print("\nSHIPPING DELIVERY DATE MISSING VALUES:")
print(shipping["DELIVERY_DATE"].isna().sum())



# Import pandas for data analysis
import pandas as pd

# Import matplotlib for visualization
import matplotlib.pyplot as plt

# Import Path for file locations
from pathlib import Path

# Define dataset folder
project_path = Path(
    r"D:\Ecommerce_Customer_Sales_Marketing_Analytics"
)
dataset_path = project_path / "dataset"

# Load orders dataset
orders = pd.read_csv(dataset_path / "ORDERS.csv")

# Convert order date into datetime format
orders["ORDER_DATE"] = pd.to_datetime(
    orders["ORDER_DATE"]
)

# Extract month and year from order date
orders["MONTH"] = (
    orders["ORDER_DATE"].dt.to_period("M")
)

# Group orders by month and calculate sales KPIs
monthly_sales = (
    orders.groupby("MONTH")
    .agg(
        TOTAL_ORDERS=("ORDER_ID", "nunique"),
        TOTAL_REVENUE=("TOTAL_AMOUNT", "sum")
    )
    .reset_index()
)

# Calculate Average Order Value
monthly_sales["AOV"] = (
    monthly_sales["TOTAL_REVENUE"]
    / monthly_sales["TOTAL_ORDERS"]
)

# Convert monthly period into readable text
monthly_sales["MONTH"] = (
    monthly_sales["MONTH"].astype(str)
)

# Display monthly sales report
print("\n========== MONTHLY SALES ANALYSIS ==========\n")

print(monthly_sales.to_string(index=False))

# Identify the month with highest revenue
best_month = monthly_sales.loc[
    monthly_sales["TOTAL_REVENUE"].idxmax()
]

print("\nHIGHEST REVENUE MONTH:")
print(best_month)

# Plot monthly revenue trend
plt.figure(figsize=(14, 6))

plt.plot(
    monthly_sales["MONTH"],
    monthly_sales["TOTAL_REVENUE"],
    marker="o"
)

plt.title("Monthly E-Commerce Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue (INR)")
plt.xticks(rotation=90)
plt.grid(True)
plt.tight_layout()

# Display chart
plt.show()
