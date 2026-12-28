
# ==========================================================
# STEP 24: PRODUCT CATEGORY REVENUE VISUALIZATION
# ==========================================================

# 1. Import required libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# 2. Define project folder paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATASET_DIR = os.path.join(BASE_DIR, "dataset")
OUTPUT_DIR = os.path.join(BASE_DIR, "visualizations")

# Create output folder if it does not exist
os.makedirs(OUTPUT_DIR, exist_ok=True)

# 3. Load required datasets
order_items = pd.read_csv(
    os.path.join(DATASET_DIR, "ORDER_ITEMS.csv")
)

products = pd.read_csv(
    os.path.join(DATASET_DIR, "PRODUCTS.csv")
)

categories = pd.read_csv(
    os.path.join(DATASET_DIR, "CATEGORIES.csv")
)

# 4. Join order items with products
sales_products = order_items.merge(
    products,
    on="PRODUCT_ID",
    how="inner"
)

# 5. Join products with categories
sales_categories = sales_products.merge(
    categories,
    on="CATEGORY_ID",
    how="inner"
)

# 6. Calculate revenue by category
category_sales = (
    sales_categories.groupby("CATEGORY_NAME")["ITEM_TOTAL"]
    .sum()
    .reset_index()
)

# 7. Convert revenue into crore
category_sales["REVENUE_CRORE"] = (
    category_sales["ITEM_TOTAL"] / 10000000
)

# 8. Calculate revenue contribution
total_revenue = category_sales["ITEM_TOTAL"].sum()

category_sales["REVENUE_PERCENTAGE"] = (
    category_sales["ITEM_TOTAL"] / total_revenue
) * 100

# 9. Sort categories by revenue
category_sales = category_sales.sort_values(
    by="REVENUE_CRORE",
    ascending=True
)

# 10. Set visualization theme
sns.set_theme(style="whitegrid")

# 11. Create horizontal bar chart
plt.figure(figsize=(13, 9))

ax = sns.barplot(
    data=category_sales,
    x="REVENUE_CRORE",
    y="CATEGORY_NAME"
)

# 12. Add chart title and labels
plt.title(
    "Product Category Revenue Analysis",
    fontsize=18,
    fontweight="bold"
)

plt.xlabel("Revenue (₹ Crore)", fontsize=12)
plt.ylabel("Product Category", fontsize=12)

# Add revenue labels
for container in ax.containers:
    ax.bar_label(
        container,
        fmt="%.2f",
        padding=3
    )

# Adjust chart spacing
plt.tight_layout()

# 13. Save chart
chart_path = os.path.join(
    OUTPUT_DIR,
    "04_category_revenue.png"
)

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

# Display chart
plt.show()

# 14. Print category summary
print("\n========== CATEGORY REVENUE SUMMARY ==========")

print(
    category_sales.sort_values(
        by="REVENUE_CRORE",
        ascending=False
    )[
        ["CATEGORY_NAME", "REVENUE_CRORE", "REVENUE_PERCENTAGE"]
    ].to_string(index=False)
)

# Identify highest and lowest revenue categories
highest_category = category_sales.iloc[-1]
lowest_category = category_sales.iloc[0]

print("\nHighest Revenue Category:", highest_category["CATEGORY_NAME"])
print("Highest Revenue (Crore):", round(highest_category["REVENUE_CRORE"], 2))

print("\nLowest Revenue Category:", lowest_category["CATEGORY_NAME"])
print("Lowest Revenue (Crore):", round(lowest_category["REVENUE_CRORE"], 2))

print("\nChart saved successfully!")
print("File Location:", chart_path)
