
import pandas as pd
import matplotlib.pyplot as plt
import os

# Project dataset and visualization paths
BASE_PATH = r"D:\Ecommerce_Customer_Sales_Marketing_Analytics"
DATA_PATH = os.path.join(BASE_PATH, "dataset")
OUTPUT_PATH = os.path.join(BASE_PATH, "visualizations")

os.makedirs(OUTPUT_PATH, exist_ok=True)

# Load order item and product datasets
order_items = pd.read_csv(os.path.join(DATA_PATH, "ORDER_ITEMS.csv"))
products = pd.read_csv(os.path.join(DATA_PATH, "PRODUCTS.csv"))

print("Order Items:", order_items.shape)
print("Products:", products.shape)

# Check required columns
required_order_columns = ["PRODUCT_ID", "QUANTITY", "ITEM_TOTAL"]
required_product_columns = ["PRODUCT_ID", "PRODUCT_NAME"]

missing_order = [
    col for col in required_order_columns
    if col not in order_items.columns
]
missing_product = [
    col for col in required_product_columns
    if col not in products.columns
]

if missing_order or missing_product:
    raise ValueError(
        f"Missing order columns: {missing_order}; "
        f"Missing product columns: {missing_product}. "
        "Check the CSV headers before continuing."
    )

# Convert numeric columns safely
order_items["QUANTITY"] = pd.to_numeric(
    order_items["QUANTITY"], errors="coerce"
)
order_items["ITEM_TOTAL"] = pd.to_numeric(
    order_items["ITEM_TOTAL"], errors="coerce"
)

# Remove rows with missing values in required fields
order_items = order_items.dropna(
    subset=["PRODUCT_ID", "QUANTITY", "ITEM_TOTAL"]
)

# Aggregate product-level sales
product_sales = (
    order_items.groupby("PRODUCT_ID")
    .agg(
        UNITS_SOLD=("QUANTITY", "sum"),
        TOTAL_REVENUE=("ITEM_TOTAL", "sum"),
        TOTAL_ORDER_ITEMS=("PRODUCT_ID", "count")
    )
    .reset_index()
)

# Add product names
product_sales = product_sales.merge(
    products[["PRODUCT_ID", "PRODUCT_NAME"]],
    on="PRODUCT_ID",
    how="left"
)

product_sales["PRODUCT_NAME"] = (
    product_sales["PRODUCT_NAME"].fillna("Unknown Product")
)

# Sort product results
top_revenue = product_sales.nlargest(10, "TOTAL_REVENUE")
top_quantity = product_sales.nlargest(10, "UNITS_SOLD")
lowest_revenue = product_sales.nsmallest(10, "TOTAL_REVENUE")

# Display business results
print("\n========== PRODUCT PERFORMANCE SUMMARY ==========")
print("Products with sales:", len(product_sales))
print("Total units sold:", int(product_sales["UNITS_SOLD"].sum()))
print(
    "Total product revenue: ₹",
    round(product_sales["TOTAL_REVENUE"].sum(), 2)
)

print("\n========== TOP 10 PRODUCTS BY REVENUE ==========")
print(
    top_revenue[
        ["PRODUCT_NAME", "UNITS_SOLD", "TOTAL_REVENUE"]
    ].to_string(index=False)
)

print("\n========== TOP 10 PRODUCTS BY QUANTITY ==========")
print(
    top_quantity[
        ["PRODUCT_NAME", "UNITS_SOLD", "TOTAL_REVENUE"]
    ].to_string(index=False)
)

print("\n========== 10 PRODUCTS WITH LOWEST REVENUE ==========")
print(
    lowest_revenue[
        ["PRODUCT_NAME", "UNITS_SOLD", "TOTAL_REVENUE"]
    ].to_string(index=False)
)

# Chart 1: Top 10 products by revenue
plt.figure(figsize=(12, 7))
plt.barh(
    top_revenue["PRODUCT_NAME"],
    top_revenue["TOTAL_REVENUE"]
)
plt.title("Top 10 Products by Revenue")
plt.xlabel("Revenue (₹)")
plt.ylabel("Product")
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig(
    os.path.join(OUTPUT_PATH, "19_top_10_products_by_revenue.png"),
    dpi=300
)
plt.show()
plt.close()

# Chart 2: Top 10 products by units sold
plt.figure(figsize=(12, 7))
plt.barh(
    top_quantity["PRODUCT_NAME"],
    top_quantity["UNITS_SOLD"]
)
plt.title("Top 10 Products by Units Sold")
plt.xlabel("Units Sold")
plt.ylabel("Product")
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig(
    os.path.join(OUTPUT_PATH, "20_top_10_products_by_quantity.png"),
    dpi=300
)
plt.show()
plt.close()

# Chart 3: 10 products with the lowest revenue
plt.figure(figsize=(12, 7))
plt.barh(
    lowest_revenue["PRODUCT_NAME"],
    lowest_revenue["TOTAL_REVENUE"]
)
plt.title("10 Products with Lowest Revenue Among Sold Products")
plt.xlabel("Revenue (₹)")
plt.ylabel("Product")
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig(
    os.path.join(OUTPUT_PATH, "21_lowest_10_products_by_revenue.png"),
    dpi=300
)
plt.show()
plt.close()

# Save complete product-level analysis for later use
product_sales.to_csv(
    os.path.join(OUTPUT_PATH, "product_performance_summary.csv"),
    index=False
)

print("\nAll product performance charts and summary saved successfully!")
