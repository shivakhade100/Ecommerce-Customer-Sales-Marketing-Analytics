
# ============================================================
# STEP 31: CUSTOMER REVIEW & RATING ANALYSIS
# Project: E-Commerce Customer, Sales & Marketing Analytics
# ============================================================

# Import required libraries
import pandas as pd
import matplotlib.pyplot as plt
import os

# ------------------------------------------------------------
# 1. DEFINE PROJECT PATHS
# ------------------------------------------------------------

BASE_PATH = r"D:\Ecommerce_Customer_Sales_Marketing_Analytics"

DATASET_PATH = os.path.join(BASE_PATH, "dataset")
OUTPUT_PATH = os.path.join(BASE_PATH, "visualizations")

os.makedirs(OUTPUT_PATH, exist_ok=True)

# ------------------------------------------------------------
# 2. LOAD CUSTOMER REVIEW DATASET
# ------------------------------------------------------------

reviews = pd.read_csv(
    os.path.join(DATASET_PATH, "CUSTOMER_REVIEWS.csv")
)

print("Customer review dataset loaded successfully!")
print("Total records:", len(reviews))

# ------------------------------------------------------------
# 3. CHECK REQUIRED COLUMNS
# ------------------------------------------------------------

required_columns = [
    "REVIEW_ID",
    "CUSTOMER_ID",
    "PRODUCT_ID",
    "RATING",
    "REVIEW_TEXT"
]

missing_columns = [
    col for col in required_columns if col not in reviews.columns
]

if missing_columns:
    raise ValueError(f"Missing columns: {missing_columns}")

# ------------------------------------------------------------
# 4. CLEAN RATING COLUMN
# ------------------------------------------------------------

reviews["RATING"] = pd.to_numeric(
    reviews["RATING"],
    errors="coerce"
)

# Remove rows with missing ratings
reviews = reviews.dropna(subset=["RATING"])

# Validate rating range
reviews = reviews[
    reviews["RATING"].between(1, 5)
]

# ------------------------------------------------------------
# 5. CALCULATE OVERALL REVIEW KPIs
# ------------------------------------------------------------

total_reviews = len(reviews)

average_rating = reviews["RATING"].mean()

unique_customers = reviews["CUSTOMER_ID"].nunique()

unique_products = reviews["PRODUCT_ID"].nunique()

print("\n========== CUSTOMER REVIEW SUMMARY ==========")

print("Total Reviews:", total_reviews)
print("Unique Customers:", unique_customers)
print("Unique Products Reviewed:", unique_products)
print("Average Rating:", round(average_rating, 2), "/ 5")

# ------------------------------------------------------------
# 6. CALCULATE RATING DISTRIBUTION
# ------------------------------------------------------------

rating_distribution = (
    reviews.groupby("RATING")
    .agg(TOTAL_REVIEWS=("REVIEW_ID", "count"))
    .reindex([1, 2, 3, 4, 5], fill_value=0)
    .reset_index()
)

rating_distribution["RATING_PERCENTAGE"] = (
    rating_distribution["TOTAL_REVIEWS"]
    / total_reviews * 100
)

print("\n========== RATING DISTRIBUTION ==========")

print(
    rating_distribution.to_string(
        index=False,
        formatters={
            "RATING_PERCENTAGE": "{:.2f}%".format
        }
    )
)

# ------------------------------------------------------------
# 7. IDENTIFY HIGHEST AND LOWEST RATING COUNTS
# ------------------------------------------------------------

highest_rating = rating_distribution.loc[
    rating_distribution["TOTAL_REVIEWS"].idxmax()
]

lowest_rating = rating_distribution.loc[
    rating_distribution["TOTAL_REVIEWS"].idxmin()
]

print("\n========== RATING INSIGHTS ==========")

print(
    "Most Common Rating:",
    int(highest_rating["RATING"]),
    "Stars"
)

print(
    "Number of Reviews:",
    int(highest_rating["TOTAL_REVIEWS"])
)

print(
    "Least Common Rating:",
    int(lowest_rating["RATING"]),
    "Stars"
)

print(
    "Number of Reviews:",
    int(lowest_rating["TOTAL_REVIEWS"])
)

# ------------------------------------------------------------
# 8. VISUALIZATION 1: RATING DISTRIBUTION
# ------------------------------------------------------------

plt.figure(figsize=(10, 6))

bars = plt.bar(
    rating_distribution["RATING"].astype(int).astype(str),
    rating_distribution["TOTAL_REVIEWS"]
)

plt.title(
    "Customer Rating Distribution",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Star Rating")
plt.ylabel("Number of Reviews")

for bar in bars:
    value = bar.get_height()

    plt.text(
        bar.get_x() + bar.get_width() / 2,
        value,
        f"{value:,.0f}",
        ha="center",
        va="bottom"
    )

plt.grid(axis="y", linestyle="--", alpha=0.4)
plt.tight_layout()

plt.savefig(
    os.path.join(
        OUTPUT_PATH,
        "16_customer_rating_distribution.png"
    ),
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# ------------------------------------------------------------
# 9. VISUALIZATION 2: RATING PERCENTAGE
# ------------------------------------------------------------

plt.figure(figsize=(9, 7))

plt.pie(
    rating_distribution["TOTAL_REVIEWS"],
    labels=[
        f"{int(rating)} Stars"
        for rating in rating_distribution["RATING"]
    ],
    autopct="%1.1f%%",
    startangle=90
)

plt.title(
    "Customer Rating Percentage Distribution",
    fontsize=16,
    fontweight="bold"
)

plt.tight_layout()

plt.savefig(
    os.path.join(
        OUTPUT_PATH,
        "17_customer_rating_percentage.png"
    ),
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# ------------------------------------------------------------
# 10. VISUALIZATION 3: AVERAGE RATING KPI
# ------------------------------------------------------------

plt.figure(figsize=(7, 5))

plt.bar(
    ["Average Rating"],
    [average_rating]
)

plt.ylim(0, 5)

plt.title(
    "Average Customer Product Rating",
    fontsize=16,
    fontweight="bold"
)

plt.ylabel("Rating out of 5")

plt.text(
    0,
    average_rating,
    f"{average_rating:.2f} / 5",
    ha="center",
    va="bottom",
    fontsize=14,
    fontweight="bold"
)

plt.grid(axis="y", linestyle="--", alpha=0.4)
plt.tight_layout()

plt.savefig(
    os.path.join(
        OUTPUT_PATH,
        "18_average_customer_rating.png"
    ),
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# ------------------------------------------------------------
# 11. SAVE RATING SUMMARY
# ------------------------------------------------------------

rating_distribution.to_csv(
    os.path.join(
        OUTPUT_PATH,
        "customer_rating_summary.csv"
    ),
    index=False
)

# ------------------------------------------------------------
# 12. FINAL OUTPUT
# ------------------------------------------------------------

print("\n========== FILES SAVED SUCCESSFULLY ==========")

print("16_customer_rating_distribution.png")
print("17_customer_rating_percentage.png")
print("18_average_customer_rating.png")
print("customer_rating_summary.csv")

print("\nEND OF STEP 31")
