
import pandas as pd

# Set the dataset folder
DATASET_PATH = r"D:\Ecommerce_Customer_Sales_Marketing_Analytics\dataset"

# Load inventory, product and category datasets
inventory = pd.read_csv(DATASET_PATH + r"\INVENTORY.csv")
products = pd.read_csv(DATASET_PATH + r"\PRODUCTS.csv")
categories = pd.read_csv(DATASET_PATH + r"\CATEGORIES.csv")

# 1. Overall inventory KPIs
print("\n========== OVERALL INVENTORY ANALYSIS ==========\n")

print("Total Inventory Records:", len(inventory))
print("Unique Products:", inventory["PRODUCT_ID"].nunique())
print("Total Stock Quantity:", inventory["STOCK_QUANTITY"].sum())

# 2. Inventory status analysis
status_analysis = inventory.groupby("INVENTORY_STATUS").agg(
    TOTAL_RECORDS=("INVENTORY_ID", "count"),
    UNIQUE_PRODUCTS=("PRODUCT_ID", "nunique"),
    TOTAL_STOCK=("STOCK_QUANTITY", "sum")
).reset_index()

status_analysis["RECORD_PERCENTAGE"] = (
    status_analysis["TOTAL_RECORDS"] / len(inventory) * 100
)

print("\n========== INVENTORY STATUS ANALYSIS ==========\n")
print(status_analysis.round(2).to_string(index=False))

# 3. Warehouse-wise inventory analysis
warehouse_analysis = inventory.groupby("WAREHOUSE_LOCATION").agg(
    TOTAL_RECORDS=("INVENTORY_ID", "count"),
    UNIQUE_PRODUCTS=("PRODUCT_ID", "nunique"),
    TOTAL_STOCK=("STOCK_QUANTITY", "sum"),
    LOW_STOCK_RECORDS=(
        "INVENTORY_STATUS",
        lambda x: (x == "Low Stock").sum()
    ),
    OUT_OF_STOCK_RECORDS=(
        "INVENTORY_STATUS",
        lambda x: (x == "Out of Stock").sum()
    )
).reset_index()

print("\n========== WAREHOUSE-WISE INVENTORY ==========\n")
print(warehouse_analysis.round(2).to_string(index=False))

# 4. Identify records requiring restocking
restock_required = inventory[
    inventory["INVENTORY_STATUS"].isin(["Low Stock", "Out of Stock"])
].copy()

# Attach product details
restock_required = restock_required.merge(
    products[["PRODUCT_ID", "PRODUCT_NAME", "CATEGORY_ID"]],
    on="PRODUCT_ID",
    how="left"
)

# Attach category names
restock_required = restock_required.merge(
    categories[["CATEGORY_ID", "CATEGORY_NAME"]],
    on="CATEGORY_ID",
    how="left"
)

# Sort by stock quantity, lowest first
restock_required = restock_required.sort_values(
    "STOCK_QUANTITY", ascending=True
)

print("\n========== PRODUCTS REQUIRING RESTOCK ==========\n")
print("Total Restock Records:", len(restock_required))
print("Unique Products Requiring Restock:",
      restock_required["PRODUCT_ID"].nunique())

print(restock_required.head(15).to_string(index=False))

# 5. Category-wise inventory analysis
product_inventory = inventory.groupby("PRODUCT_ID").agg(
    TOTAL_STOCK=("STOCK_QUANTITY", "sum")
).reset_index()

product_inventory = product_inventory.merge(
    products[["PRODUCT_ID", "CATEGORY_ID"]],
    on="PRODUCT_ID",
    how="left"
)

product_inventory = product_inventory.merge(
    categories[["CATEGORY_ID", "CATEGORY_NAME"]],
    on="CATEGORY_ID",
    how="left"
)

category_inventory = product_inventory.groupby("CATEGORY_NAME").agg(
    TOTAL_PRODUCTS=("PRODUCT_ID", "nunique"),
    TOTAL_STOCK=("TOTAL_STOCK", "sum"),
    AVERAGE_STOCK_PER_PRODUCT=("TOTAL_STOCK", "mean")
).reset_index()

category_inventory = category_inventory.sort_values(
    "TOTAL_STOCK", ascending=False
)

print("\n========== CATEGORY-WISE INVENTORY ==========\n")
print(category_inventory.round(2).to_string(index=False))
