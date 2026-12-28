
import os
import pandas as pd

# Dataset folder
folder = r"D:\Ecommerce_Customer_Sales_Marketing_Analytics\Dataset"

# Expected CSV files
files = [
    "CUSTOMERS.csv",
    "PRODUCTS.csv",
    "CATEGORIES.csv",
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

print("=" * 65)
print("       E-COMMERCE DATASET VALIDATION")
print("=" * 65)

all_valid = True

for file in files:

    path = os.path.join(folder, file)

    if os.path.exists(path):

        df = pd.read_csv(path)

        print("\nFile:", file)
        print("Rows:", len(df))
        print("Columns:", len(df.columns))
        print("Missing values:", df.isnull().sum().sum())
        print("Duplicate rows:", df.duplicated().sum())

    else:
        print("\nMISSING FILE:", file)
        all_valid = False

print("\n" + "=" * 65)

if all_valid:
    print("ALL 12 DATASET FILES FOUND!")
else:
    print("SOME FILES ARE MISSING. PLEASE CHECK THE FOLDER.")

print("=" * 65)
