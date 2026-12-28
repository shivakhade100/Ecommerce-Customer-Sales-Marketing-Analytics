
import pandas as pd
import matplotlib.pyplot as plt
import os

# Project paths
BASE_PATH = r"D:\Ecommerce_Customer_Sales_Marketing_Analytics"
DATA_PATH = os.path.join(BASE_PATH, "dataset")
OUTPUT_PATH = os.path.join(BASE_PATH, "visualizations")

os.makedirs(OUTPUT_PATH, exist_ok=True)

# Load datasets
inventory = pd.read_csv(os.path.join(DATA_PATH, "INVENTORY.csv"))
products = pd.read_csv(os.path.join(DATA_PATH, "PRODUCTS.csv"))

print("Inventory:", inventory.shape)
print("Products:", products.shape)

# Validate required columns
required_inventory = [
    "PRODUCT_ID", "WAREHOUSE_LOCATION",
    "STOCK_QUANTITY", "REORDER_LEVEL", "INVENTORY_STATUS"
]

for column in required_inventory:
    if column not in inventory.columns:
        raise ValueError(f"Missing inventory column: {column}")

if "PRODUCT_ID" not in products.columns:
    raise ValueError("PRODUCT_ID missing from PRODUCTS.csv")

# Convert stock fields to numeric
inventory["STOCK_QUANTITY"] = pd.to_numeric(
    inventory["STOCK_QUANTITY"], errors="coerce"
)
inventory["REORDER_LEVEL"] = pd.to_numeric(
    inventory["REORDER_LEVEL"], errors="coerce"
)

inventory = inventory.dropna(
    subset=["PRODUCT_ID", "STOCK_QUANTITY", "REORDER_LEVEL"]
)

# Overall inventory summary
status_summary = (
    inventory.groupby("INVENTORY_STATUS")
    .agg(
        INVENTORY_RECORDS=("PRODUCT_ID", "count"),
        UNIQUE_PRODUCTS=("PRODUCT_ID", "nunique"),
        TOTAL_STOCK=("STOCK_QUANTITY", "sum")
    )
    .reset_index()
)

# Warehouse-level summary
warehouse_summary = (
    inventory.groupby("WAREHOUSE_LOCATION")
    .agg(
        TOTAL_STOCK=("STOCK_QUANTITY", "sum"),
        TOTAL_RECORDS=("PRODUCT_ID", "count"),
        LOW_STOCK_RECORDS=(
            "INVENTORY_STATUS",
            lambda x: (x == "Low Stock").sum()
        ),
        OUT_OF_STOCK_RECORDS=(
            "INVENTORY_STATUS",
            lambda x: (x == "Out of Stock").sum()
        )
    )
    .reset_index()
)

# Identify records that need restocking
restock_inventory = inventory[
    inventory["INVENTORY_STATUS"].isin(
        ["Low Stock", "Out of Stock"]
    )
].copy()

# Identify unique products needing restocking
restock_products = restock_inventory[
    ["PRODUCT_ID"]
].drop_duplicates().merge(
    products,
    on="PRODUCT_ID",
    how="left"
)

# Display summary
print("\n========== INVENTORY SUMMARY ==========")
print("Total inventory records:", len(inventory))
print("Unique products:", inventory["PRODUCT_ID"].nunique())
print("Total stock quantity:", int(inventory["STOCK_QUANTITY"].sum()))

print("\n========== STOCK STATUS SUMMARY ==========")
print(status_summary.to_string(index=False))

print("\n========== WAREHOUSE PERFORMANCE ==========")
print(warehouse_summary.to_string(index=False))

print("\n========== RESTOCKING SUMMARY ==========")
print("Records requiring restock:", len(restock_inventory))
print("Unique products requiring restock:",
      restock_inventory["PRODUCT_ID"].nunique())
print("Out-of-stock records:",
      (inventory["INVENTORY_STATUS"] == "Out of Stock").sum())

print("\n========== PRODUCTS REQUIRING RESTOCK ==========")
print(
    restock_products[
        ["PRODUCT_ID", "PRODUCT_NAME"]
    ].head(20).to_string(index=False)
)

# Chart 1: Inventory status distribution
plt.figure(figsize=(9, 6))
plt.pie(
    status_summary["INVENTORY_RECORDS"],
    labels=status_summary["INVENTORY_STATUS"],
    autopct="%1.1f%%",
    startangle=90
)
plt.title("Inventory Status Distribution")
plt.tight_layout()
plt.savefig(
    os.path.join(OUTPUT_PATH, "25_inventory_status_distribution.png"),
    dpi=300
)
plt.show()
plt.close()

# Chart 2: Warehouse-wise stock quantity
plt.figure(figsize=(10, 6))
plt.bar(
    warehouse_summary["WAREHOUSE_LOCATION"],
    warehouse_summary["TOTAL_STOCK"]
)
plt.title("Warehouse-wise Stock Availability")
plt.xlabel("Warehouse")
plt.ylabel("Total Stock Quantity")
plt.tight_layout()
plt.savefig(
    os.path.join(OUTPUT_PATH, "26_warehouse_stock_comparison.png"),
    dpi=300
)
plt.show()
plt.close()

# Chart 3: Low stock and out-of-stock records by warehouse
plt.figure(figsize=(10, 6))
plt.bar(
    warehouse_summary["WAREHOUSE_LOCATION"],
    warehouse_summary["LOW_STOCK_RECORDS"],
    label="Low Stock"
)
plt.bar(
    warehouse_summary["WAREHOUSE_LOCATION"],
    warehouse_summary["OUT_OF_STOCK_RECORDS"],
    bottom=warehouse_summary["LOW_STOCK_RECORDS"],
    label="Out of Stock"
)
plt.title("Restocking Requirements by Warehouse")
plt.xlabel("Warehouse")
plt.ylabel("Inventory Records")
plt.legend()
plt.tight_layout()
plt.savefig(
    os.path.join(OUTPUT_PATH, "27_warehouse_restocking_requirements.png"),
    dpi=300
)
plt.show()
plt.close()

# Save inventory reports
status_summary.to_csv(
    os.path.join(OUTPUT_PATH, "inventory_status_summary.csv"),
    index=False
)

warehouse_summary.to_csv(
    os.path.join(OUTPUT_PATH, "warehouse_inventory_summary.csv"),
    index=False
)

restock_inventory.to_csv(
    os.path.join(OUTPUT_PATH, "inventory_restock_required.csv"),
    index=False
)

print("\nAll inventory charts and summary files saved successfully!")
