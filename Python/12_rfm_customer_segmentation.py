
# Import pandas for data analysis
import pandas as pd

# Import Path to locate the dataset
from pathlib import Path

# Import datetime to calculate recency
from datetime import datetime

# Define project and dataset folder
project_path = Path(
    r"D:\Ecommerce_Customer_Sales_Marketing_Analytics"
)
dataset_path = project_path / "dataset"

# Load orders dataset
orders = pd.read_csv(dataset_path / "ORDERS.csv")

# Convert order date into datetime format
orders["ORDER_DATE"] = pd.to_datetime(
    orders["ORDER_DATE"],
    errors="coerce"
)

# Remove records with invalid order dates
orders = orders.dropna(subset=["ORDER_DATE"]).copy()

# Use the latest order date in the dataset as the analysis reference date
# Adding one day ensures the most recent order has recency of at least 1 day
reference_date = orders["ORDER_DATE"].max() + pd.Timedelta(days=1)

# Calculate Recency, Frequency and Monetary for each customer
rfm = (
    orders.groupby("CUSTOMER_ID")
    .agg(
        LAST_PURCHASE=("ORDER_DATE", "max"),
        FREQUENCY=("ORDER_ID", "nunique"),
        MONETARY=("TOTAL_AMOUNT", "sum")
    )
    .reset_index()
)

# Calculate days since the customer's last purchase
rfm["RECENCY"] = (
    reference_date - rfm["LAST_PURCHASE"]
).dt.days

# Assign RFM scores from 1 to 5
# Lower recency is better, so sort Recency in descending order
rfm["R_SCORE"] = pd.qcut(
    rfm["RECENCY"].rank(method="first", ascending=False),
    5,
    labels=[1, 2, 3, 4, 5]
).astype(int)

# Higher frequency and monetary values receive higher scores
rfm["F_SCORE"] = pd.qcut(
    rfm["FREQUENCY"].rank(method="first"),
    5,
    labels=[1, 2, 3, 4, 5]
).astype(int)

rfm["M_SCORE"] = pd.qcut(
    rfm["MONETARY"].rank(method="first"),
    5,
    labels=[1, 2, 3, 4, 5]
).astype(int)

# Create a function to classify customers using RFM scores
def assign_rfm_segment(row):

    r = row["R_SCORE"]
    f = row["F_SCORE"]
    m = row["M_SCORE"]

    # Recent, frequent and high-spending customers
    if r >= 4 and f >= 4 and m >= 4:
        return "CHAMPIONS"

    # Customers who purchase frequently
    elif r >= 3 and f >= 4:
        return "LOYAL CUSTOMERS"

    # Recent customers with low purchase frequency
    elif r >= 4 and f <= 2:
        return "NEW CUSTOMERS"

    # Customers who have not purchased recently
    # but have purchased frequently in the past
    elif r <= 2 and f >= 3:
        return "AT RISK"

    # Customers with low recency and frequency scores
    elif r <= 2 and f <= 2:
        return "LOST CUSTOMERS"

    # Other customers with potential to become loyal
    else:
        return "POTENTIAL LOYALISTS"


# Apply customer segmentation
rfm["CUSTOMER_SEGMENT"] = rfm.apply(
    assign_rfm_segment,
    axis=1
)

# Display a sample of customer RFM scores
print("\n========== RFM CUSTOMER SAMPLE ==========\n")

print(
    rfm[
        [
            "CUSTOMER_ID",
            "RECENCY",
            "FREQUENCY",
            "MONETARY",
            "R_SCORE",
            "F_SCORE",
            "M_SCORE",
            "CUSTOMER_SEGMENT"
        ]
    ].head(10).to_string(index=False)
)

# Summarize customers and revenue by RFM segment
rfm_summary = (
    rfm.groupby("CUSTOMER_SEGMENT")
    .agg(
        TOTAL_CUSTOMERS=("CUSTOMER_ID", "nunique"),
        SEGMENT_REVENUE=("MONETARY", "sum"),
        AVG_CUSTOMER_REVENUE=("MONETARY", "mean")
    )
    .reset_index()
)

# Calculate total revenue contribution
total_revenue = rfm_summary["SEGMENT_REVENUE"].sum()

rfm_summary["REVENUE_CONTRIBUTION"] = (
    rfm_summary["SEGMENT_REVENUE"]
    / total_revenue
) * 100

# Display final RFM segmentation report
print("\n========== RFM SEGMENTATION SUMMARY ==========\n")

print(
    rfm_summary.to_string(
        index=False,
        formatters={
            "SEGMENT_REVENUE": "{:,.2f}".format,
            "AVG_CUSTOMER_REVENUE": "{:,.2f}".format,
            "REVENUE_CONTRIBUTION": "{:.2f}%".format
        }
    )
)
