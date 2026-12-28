
# ============================================================
# STEP 28: CUSTOMER ACQUISITION TREND VISUALIZATION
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

# Create visualizations folder if it does not exist
os.makedirs(OUTPUT_PATH, exist_ok=True)

# ------------------------------------------------------------
# 2. LOAD CUSTOMER DATASET
# ------------------------------------------------------------

customers = pd.read_csv(
    os.path.join(DATASET_PATH, "CUSTOMERS.csv")
)

print("Customer dataset loaded successfully!")
print("Total records:", len(customers))

# ------------------------------------------------------------
# 3. INSPECT ORIGINAL REGISTRATION DATES
# ------------------------------------------------------------

print("\nOriginal Registration Date Samples:")
print(customers["REGISTRATION_DATE"].head(15).to_list())

# ------------------------------------------------------------
# 4. CONVERT REGISTRATION DATE
# ------------------------------------------------------------

# CSV dates use ISO format: YYYY-MM-DD
customers["REGISTRATION_DATE"] = pd.to_datetime(
    customers["REGISTRATION_DATE"],
    format="%Y-%m-%d",
    errors="coerce"
)

# Check invalid or missing registration dates
invalid_dates = customers["REGISTRATION_DATE"].isna().sum()

print("\nInvalid Registration Dates:", invalid_dates)

# Stop execution if invalid dates are found
if invalid_dates > 0:
    raise ValueError(
        "Invalid registration dates found. Please check the CSV."
    )

# ------------------------------------------------------------
# 5. CREATE REGISTRATION MONTH
# ------------------------------------------------------------

# Convert each registration date into its month
customers["REGISTRATION_MONTH"] = (
    customers["REGISTRATION_DATE"].dt.to_period("M").dt.to_timestamp()
)

# ------------------------------------------------------------
# 6. CALCULATE MONTHLY CUSTOMER ACQUISITION
# ------------------------------------------------------------

monthly_acquisition = (
    customers.groupby("REGISTRATION_MONTH")
    .agg(NEW_CUSTOMERS=("CUSTOMER_ID", "nunique"))
    .reset_index()
    .sort_values("REGISTRATION_MONTH")
)

# ------------------------------------------------------------
# 7. DISPLAY CUSTOMER ACQUISITION SUMMARY
# ------------------------------------------------------------

total_customers = customers["CUSTOMER_ID"].nunique()

print("\n========== CUSTOMER ACQUISITION SUMMARY ==========")

print("Total Registered Customers:", total_customers)

print(
    "Total Months Analyzed:",
    len(monthly_acquisition)
)

print("\nMonthly Acquisition Data:")
print(monthly_acquisition.to_string(index=False))

# ------------------------------------------------------------
# 8. IDENTIFY HIGHEST AND LOWEST COMPLETE MONTHS
# ------------------------------------------------------------

# December 2026 is a partial month because the current date
# is December 12, 2026. Exclude it from complete-month analysis.
current_date = pd.Timestamp.today()
current_month = current_date.to_period("M").to_timestamp()

complete_months = monthly_acquisition[
    monthly_acquisition["REGISTRATION_MONTH"] < current_month
]

if complete_months.empty:
    raise ValueError("No complete months available for analysis.")

highest_month = complete_months.loc[
    complete_months["NEW_CUSTOMERS"].idxmax()
]

lowest_month = complete_months.loc[
    complete_months["NEW_CUSTOMERS"].idxmin()
]

print("\n========== ACQUISITION INSIGHTS ==========")

print(
    "Highest Acquisition Month:",
    highest_month["REGISTRATION_MONTH"].strftime("%B %Y")
)

print(
    "Highest New Customers:",
    int(highest_month["NEW_CUSTOMERS"])
)

print(
    "Lowest Complete Month:",
    lowest_month["REGISTRATION_MONTH"].strftime("%B %Y")
)

print(
    "Lowest New Customers:",
    int(lowest_month["NEW_CUSTOMERS"])
)

# ------------------------------------------------------------
# 9. CREATE CUSTOMER ACQUISITION TREND CHART
# ------------------------------------------------------------

plt.figure(figsize=(16, 7))

plt.plot(
    monthly_acquisition["REGISTRATION_MONTH"],
    monthly_acquisition["NEW_CUSTOMERS"],
    marker="o",
    linewidth=2,
    markersize=5
)

plt.title(
    "Monthly Customer Acquisition Trend",
    fontsize=17,
    fontweight="bold"
)

plt.xlabel("Registration Month", fontsize=12)
plt.ylabel("New Customers", fontsize=12)

plt.xticks(
    monthly_acquisition["REGISTRATION_MONTH"],
    monthly_acquisition["REGISTRATION_MONTH"].dt.strftime("%b-%Y"),
    rotation=45
)

plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()

# ------------------------------------------------------------
# 10. SAVE VISUALIZATION
# ------------------------------------------------------------

chart_path = os.path.join(
    OUTPUT_PATH,
    "10_customer_acquisition_trend.png"
)

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nChart saved successfully!")
print("File Location:", chart_path)

print("\nEND OF CUSTOMER ACQUISITION VISUALIZATION")
