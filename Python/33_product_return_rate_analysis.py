
import pandas as pd
import matplotlib.pyplot as plt
import os

# Define project paths
BASE_PATH = r"D:\Ecommerce_Customer_Sales_Marketing_Analytics"
DATA_PATH = os.path.join(BASE_PATH, "dataset")
OUTPUT_PATH = os.path.join(BASE_PATH, "visualizations")

os.makedirs(OUTPUT_PATH, exist_ok=True)

# Load datasets
order_items = pd.read_csv(os.path.join(DATA_PATH, "ORDER_ITEMS.csv"))
returns = pd.read_csv(os.path.join(DATA_PATH, "PRODUCT_RETURNS.csv"))
products = pd.read_csv(os.path.join(DATA_PATH, "PRODUCTS.csv"))

print("Order Items:", order_items.shape)
print("Returns:", returns.shape)
print("Products:", products.shape)

# Validate required columns
required = {
    "ORDER_ITEMS": ["ORDER_ITEM_ID", "PRODUCT_ID"],
    "PRODUCT_RETURNS": [
        "ORDER_ITEM_ID", "PRODUCT_ID",
        "RETURN_REASON", "REFUND_AMOUNT", "RETURN_STATUS"
    ],
    "PRODUCTS": ["PRODUCT_ID", "PRODUCT_NAME"]
}

datasets = {
    "ORDER_ITEMS": order_items,
    "PRODUCT_RETURNS": returns,
    "PRODUCTS": products
}

for dataset_name, columns in required.items():
    missing = [col for col in columns if col not in datasets[dataset_name].columns]
    if missing:
        raise ValueError(
            f"{dataset_name} is missing required columns: {missing}"
        )

# Convert refund amount to numeric
returns["REFUND_AMOUNT"] = pd.to_numeric(
    returns["REFUND_AMOUNT"], errors="coerce"
)

# Count order item records and returned order item records
product_purchases = (
    order_items.groupby("PRODUCT_ID")
    .agg(TOTAL_ORDER_ITEMS=("ORDER_ITEM_ID", "nunique"))
    .reset_index()
)

product_returns = (
    returns.groupby("PRODUCT_ID")
    .agg(
        TOTAL_RETURNED_ITEMS=("ORDER_ITEM_ID", "nunique"),
        TOTAL_REFUND=("REFUND_AMOUNT", "sum")
    )
    .reset_index()
)

# Combine purchase and return information
analysis = product_purchases.merge(
    product_returns,
    on="PRODUCT_ID",
    how="left"
)

analysis[["TOTAL_RETURNED_ITEMS", "TOTAL_REFUND"]] = (
    analysis[["TOTAL_RETURNED_ITEMS", "TOTAL_REFUND"]].fillna(0)
)

# Calculate return rate
analysis["RETURN_RATE"] = (
    analysis["TOTAL_RETURNED_ITEMS"]
    / analysis["TOTAL_ORDER_ITEMS"]
    * 100
)

# Add product names
analysis = analysis.merge(
    products[["PRODUCT_ID", "PRODUCT_NAME"]],
    on="PRODUCT_ID",
    how="left"
)

analysis["PRODUCT_NAME"] = (
    analysis["PRODUCT_NAME"].fillna("Unknown Product")
)

# Sort products by return rate
top_return_rate = analysis.nlargest(10, "RETURN_RATE")

# Sort products by total returned items
top_returned = analysis.nlargest(10, "TOTAL_RETURNED_ITEMS")

# Sort products by refund amount
top_refunds = analysis.nlargest(10, "TOTAL_REFUND")

# Display summary
print("\n========== PRODUCT RETURN ANALYSIS ==========")
print("Products analyzed:", len(analysis))
print("Total purchased order items:", int(analysis["TOTAL_ORDER_ITEMS"].sum()))
print("Total returned order items:", int(analysis["TOTAL_RETURNED_ITEMS"].sum()))
print("Overall return rate:",
      round(
          analysis["TOTAL_RETURNED_ITEMS"].sum()
          / analysis["TOTAL_ORDER_ITEMS"].sum() * 100, 2
      ), "%")
print("Total refund amount: ₹",
      round(analysis["TOTAL_REFUND"].sum(), 2))

print("\n========== TOP 10 PRODUCTS BY RETURN RATE ==========")
print(
    top_return_rate[
        ["PRODUCT_NAME", "TOTAL_ORDER_ITEMS",
         "TOTAL_RETURNED_ITEMS", "RETURN_RATE"]
    ].to_string(index=False)
)

print("\n========== TOP 10 PRODUCTS BY RETURNED ITEMS ==========")
print(
    top_returned[
        ["PRODUCT_NAME", "TOTAL_RETURNED_ITEMS", "TOTAL_REFUND"]
    ].to_string(index=False)
)

print("\n========== TOP 10 PRODUCTS BY REFUND AMOUNT ==========")
print(
    top_refunds[
        ["PRODUCT_NAME", "TOTAL_RETURNED_ITEMS", "TOTAL_REFUND"]
    ].to_string(index=False)
)

# Chart 1: Top 10 products by return rate
plt.figure(figsize=(12, 7))
plt.barh(
    top_return_rate["PRODUCT_NAME"],
    top_return_rate["RETURN_RATE"]
)
plt.title("Top 10 Products by Return Rate")
plt.xlabel("Return Rate (%)")
plt.ylabel("Product")
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig(
    os.path.join(OUTPUT_PATH, "22_top_products_by_return_rate.png"),
    dpi=300
)
plt.show()
plt.close()

# Chart 2: Top 10 products by returned items
plt.figure(figsize=(12, 7))
plt.barh(
    top_returned["PRODUCT_NAME"],
    top_returned["TOTAL_RETURNED_ITEMS"]
)
plt.title("Top 10 Products by Returned Items")
plt.xlabel("Returned Order Items")
plt.ylabel("Product")
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig(
    os.path.join(OUTPUT_PATH, "23_top_products_by_returned_items.png"),
    dpi=300
)
plt.show()
plt.close()

# Chart 3: Top 10 products by refund amount
plt.figure(figsize=(12, 7))
plt.barh(
    top_refunds["PRODUCT_NAME"],
    top_refunds["TOTAL_REFUND"]
)
plt.title("Top 10 Products by Refund Amount")
plt.xlabel("Refund Amount (₹)")
plt.ylabel("Product")
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig(
    os.path.join(OUTPUT_PATH, "24_top_products_by_refund_amount.png"),
    dpi=300
)
plt.show()
plt.close()

# Save complete analysis
analysis.to_csv(
    os.path.join(OUTPUT_PATH, "product_return_rate_summary.csv"),
    index=False
)

print("\nAll product return analysis charts and CSV saved successfully!")
