
import pandas as pd

# Set the dataset folder
DATASET_PATH = r"D:\Ecommerce_Customer_Sales_Marketing_Analytics\dataset"

# Load the required datasets
returns = pd.read_csv(DATASET_PATH + r"\PRODUCT_RETURNS.csv")
order_items = pd.read_csv(DATASET_PATH + r"\ORDER_ITEMS.csv")
products = pd.read_csv(DATASET_PATH + r"\PRODUCTS.csv")
categories = pd.read_csv(DATASET_PATH + r"\CATEGORIES.csv")

# 1. Overall return KPIs
print("\n========== OVERALL RETURN ANALYSIS ==========\n")

print("Total Return Records:", len(returns))
print("Unique Returned Order Items:", returns["ORDER_ITEM_ID"].nunique())
print("Total Refund Amount:", round(returns["REFUND_AMOUNT"].sum(), 2))
print("Average Refund Amount:", round(returns["REFUND_AMOUNT"].mean(), 2))

# 2. Return reason analysis
reason_analysis = returns.groupby("RETURN_REASON").agg(
    TOTAL_RETURNS=("RETURN_ID", "count"),
    TOTAL_REFUND=("REFUND_AMOUNT", "sum")
).reset_index()

reason_analysis["RETURN_PERCENTAGE"] = (
    reason_analysis["TOTAL_RETURNS"] / len(returns) * 100
)

reason_analysis = reason_analysis.sort_values(
    "TOTAL_RETURNS", ascending=False
)

print("\n========== RETURN REASON ANALYSIS ==========\n")
print(reason_analysis.round(2).to_string(index=False))

# 3. Return status analysis
status_analysis = returns.groupby("RETURN_STATUS").agg(
    TOTAL_RETURNS=("RETURN_ID", "count"),
    TOTAL_REFUND=("REFUND_AMOUNT", "sum")
).reset_index()

print("\n========== RETURN STATUS ANALYSIS ==========\n")
print(status_analysis.round(2).to_string(index=False))

# 4. Prepare category-level return data
# Attach category information to every purchased order item
item_details = order_items.merge(
    products[["PRODUCT_ID", "CATEGORY_ID"]],
    on="PRODUCT_ID",
    how="left"
)

item_details = item_details.merge(
    categories[["CATEGORY_ID", "CATEGORY_NAME"]],
    on="CATEGORY_ID",
    how="left"
)

# Count all purchased order-item records by category
category_purchases = item_details.groupby("CATEGORY_NAME").agg(
    TOTAL_ORDER_ITEMS=("ORDER_ITEM_ID", "nunique")
).reset_index()

# Attach category information to returned order items
returned_items = returns[["ORDER_ITEM_ID"]].drop_duplicates().merge(
    item_details[["ORDER_ITEM_ID", "CATEGORY_NAME"]],
    on="ORDER_ITEM_ID",
    how="left"
)

# Count returned order-item records by category
category_returns = returned_items.groupby("CATEGORY_NAME").agg(
    RETURNED_ITEMS=("ORDER_ITEM_ID", "nunique")
).reset_index()

# Combine purchase and return counts
category_analysis = category_purchases.merge(
    category_returns,
    on="CATEGORY_NAME",
    how="left"
)

# Replace missing return counts with zero
category_analysis["RETURNED_ITEMS"] = (
    category_analysis["RETURNED_ITEMS"].fillna(0)
)

# Calculate category return rate
category_analysis["RETURN_RATE"] = (
    category_analysis["RETURNED_ITEMS"]
    / category_analysis["TOTAL_ORDER_ITEMS"]
) * 100

category_analysis = category_analysis.sort_values(
    "RETURN_RATE", ascending=False
)

print("\n========== CATEGORY-WISE RETURN ANALYSIS ==========\n")
print(category_analysis.round(2).to_string(index=False))
