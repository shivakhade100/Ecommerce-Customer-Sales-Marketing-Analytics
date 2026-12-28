
import pandas as pd

DATASET_PATH = r"D:\Ecommerce_Customer_Sales_Marketing_Analytics\dataset"

# Load reviews and product details
reviews = pd.read_csv(DATASET_PATH + r"\CUSTOMER_REVIEWS.csv")
products = pd.read_csv(DATASET_PATH + r"\PRODUCTS.csv")
categories = pd.read_csv(DATASET_PATH + r"\CATEGORIES.csv")

# Overall review KPIs
print("\n========== OVERALL REVIEW ANALYSIS ==========\n")
print("Total Reviews:", len(reviews))
print("Average Rating:", round(reviews["RATING"].mean(), 2))
print("Median Rating:", reviews["RATING"].median())

# Rating distribution
rating_distribution = reviews.groupby("RATING").size().reset_index(name="REVIEW_COUNT")
rating_distribution["PERCENTAGE"] = (
    rating_distribution["REVIEW_COUNT"] / len(reviews) * 100
)

print("\n========== RATING DISTRIBUTION ==========\n")
print(rating_distribution.round(2).to_string(index=False))

# Review performance by product
product_reviews = reviews.groupby("PRODUCT_ID").agg(
    REVIEW_COUNT=("REVIEW_ID", "count"),
    AVERAGE_RATING=("RATING", "mean")
).reset_index()

# Join product and category details
product_reviews = product_reviews.merge(
    products[["PRODUCT_ID", "PRODUCT_NAME", "CATEGORY_ID"]],
    on="PRODUCT_ID",
    how="left"
)

product_reviews = product_reviews.merge(
    categories[["CATEGORY_ID", "CATEGORY_NAME"]],
    on="CATEGORY_ID",
    how="left"
)

# Show products with the lowest average ratings, requiring at least 5 reviews
low_rated_products = product_reviews[
    product_reviews["REVIEW_COUNT"] >= 5
].sort_values("AVERAGE_RATING", ascending=True).head(10)

print("\n========== 10 LOWEST-RATED PRODUCTS (MIN 5 REVIEWS) ==========\n")
print(low_rated_products.round(2).to_string(index=False))

# Category-level ratings
category_analysis = product_reviews.groupby("CATEGORY_NAME").agg(
    PRODUCTS_REVIEWED=("PRODUCT_ID", "nunique"),
    TOTAL_REVIEWS=("REVIEW_COUNT", "sum"),
    AVERAGE_RATING=("AVERAGE_RATING", "mean")
).reset_index()

category_analysis = category_analysis.sort_values(
    "AVERAGE_RATING", ascending=True
)

print("\n========== CATEGORY RATING ANALYSIS ==========\n")
print(category_analysis.round(2).to_string(index=False))
