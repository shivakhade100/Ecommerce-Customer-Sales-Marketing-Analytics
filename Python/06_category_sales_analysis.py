
# Import pandas for data analysis
import pandas as pd

# Import matplotlib for charts
import matplotlib.pyplot as plt

# Import Path to locate the datasets
from pathlib import Path

# Define the dataset folder
project_path = Path(
    r"D:\Ecommerce_Customer_Sales_Marketing_Analytics"
)
dataset_path = project_path / "dataset"

# Load the three required datasets
order_items = pd.read_csv(dataset_path / "ORDER_ITEMS.csv")
products = pd.read_csv(dataset_path / "PRODUCTS.csv")
categories = pd.read_csv(dataset_path / "CATEGORIES.csv")

# Join order items with product information
sales = order_items.merge(
    products,
    on="PRODUCT_ID",
    how="left"
)

# Join product information with category names
sales = sales.merge(
    categories,
    on="CATEGORY_ID",
    how="left"
)

# Calculate category-wise sales performance
category_sales = (
    sales.groupby("CATEGORY_NAME")
    .agg(
        TOTAL_ORDERS=("ORDER_ID", "nunique"),
        TOTAL_UNITS=("QUANTITY", "sum"),
        TOTAL_REVENUE=("ITEM_TOTAL", "sum")
    )
    .reset_index()
)

# Calculate average revenue per order item
category_sales["AVG_ITEM_REVENUE"] = (
    category_sales["TOTAL_REVENUE"]
    / category_sales["TOTAL_ORDERS"]
)

# Calculate revenue contribution percentage
total_revenue = category_sales["TOTAL_REVENUE"].sum()

category_sales["REVENUE_CONTRIBUTION"] = (
    category_sales["TOTAL_REVENUE"]
    / total_revenue
) * 100

# Sort categories by revenue
category_sales = category_sales.sort_values(
    by="TOTAL_REVENUE",
    ascending=False
)

# Display the category performance report
print("\n========== PRODUCT CATEGORY SALES ANALYSIS ==========\n")

print(
    category_sales.to_string(
        index=False,
        formatters={
            "TOTAL_REVENUE": "{:,.2f}".format,
            "AVG_ITEM_REVENUE": "{:,.2f}".format,
            "REVENUE_CONTRIBUTION": "{:.2f}%".format
        }
    )
)

# Display the highest revenue category
print("\nHIGHEST REVENUE CATEGORY:")
print(category_sales.iloc[0]["CATEGORY_NAME"])

# Plot top 10 categories by revenue
top_categories = category_sales.head(10)

plt.figure(figsize=(12, 6))

plt.bar(
    top_categories["CATEGORY_NAME"],
    top_categories["TOTAL_REVENUE"]
)

plt.title("Top 10 Product Categories by Revenue")
plt.xlabel("Product Category")
plt.ylabel("Revenue (INR)")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()

plt.show()
