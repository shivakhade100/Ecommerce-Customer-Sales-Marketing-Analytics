
# ============================================================
# STEP 30: CUSTOMER SESSION FUNNEL ANALYSIS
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

# Create visualization folder if it does not exist
os.makedirs(OUTPUT_PATH, exist_ok=True)

# ------------------------------------------------------------
# 2. LOAD CUSTOMER SESSION DATA
# ------------------------------------------------------------

sessions = pd.read_csv(
    os.path.join(DATASET_PATH, "CUSTOMER_SESSIONS.csv")
)

print("Customer session dataset loaded successfully!")
print("Total records:", len(sessions))

# ------------------------------------------------------------
# 3. CHECK REQUIRED COLUMNS
# ------------------------------------------------------------

required_columns = [
    "SESSION_ID",
    "ADDED_TO_CART",
    "CHECKOUT_STARTED",
    "PURCHASE_COMPLETED"
]

missing_columns = [
    col for col in required_columns if col not in sessions.columns
]

if missing_columns:
    raise ValueError(f"Missing columns: {missing_columns}")

# ------------------------------------------------------------
# 4. CLEAN SESSION FLAGS
# ------------------------------------------------------------

# Convert Yes/No values into a consistent lowercase format
flag_columns = [
    "ADDED_TO_CART",
    "CHECKOUT_STARTED",
    "PURCHASE_COMPLETED"
]

for col in flag_columns:
    sessions[col] = (
        sessions[col]
        .astype("string")
        .str.strip()
        .str.lower()
    )

# Validate the values in each flag column
for col in flag_columns:
    invalid_values = sessions[
        ~sessions[col].isin(["yes", "no"])
    ][col].dropna().unique()

    if len(invalid_values) > 0:
        raise ValueError(
            f"Unexpected values in {col}: {invalid_values}"
        )

# ------------------------------------------------------------
# 5. CALCULATE FUNNEL COUNTS
# ------------------------------------------------------------

total_sessions = sessions["SESSION_ID"].nunique()

added_to_cart = (
    sessions["ADDED_TO_CART"] == "yes"
).sum()

checkout_started = (
    sessions["CHECKOUT_STARTED"] == "yes"
).sum()

purchase_completed = (
    sessions["PURCHASE_COMPLETED"] == "yes"
).sum()

# Create funnel summary
funnel_data = pd.DataFrame({
    "FUNNEL_STAGE": [
        "Total Sessions",
        "Added to Cart",
        "Checkout Started",
        "Purchase Completed"
    ],
    "TOTAL_SESSIONS": [
        total_sessions,
        added_to_cart,
        checkout_started,
        purchase_completed
    ]
})

# ------------------------------------------------------------
# 6. CALCULATE CONVERSION RATES
# ------------------------------------------------------------

# Percentage of total sessions reaching each stage
funnel_data["CONVERSION_RATE"] = (
    funnel_data["TOTAL_SESSIONS"]
    / total_sessions * 100
)

# Percentage lost compared with the previous stage
funnel_data["DROP_OFF_RATE"] = (
    100 - funnel_data["CONVERSION_RATE"]
)

# ------------------------------------------------------------
# 7. DISPLAY FUNNEL SUMMARY
# ------------------------------------------------------------

print("\n========== CUSTOMER SESSION FUNNEL ==========")

print(
    funnel_data.to_string(
        index=False,
        formatters={
            "CONVERSION_RATE": "{:.2f}%".format,
            "DROP_OFF_RATE": "{:.2f}%".format
        }
    )
)

# ------------------------------------------------------------
# 8. CALCULATE KEY BUSINESS METRICS
# ------------------------------------------------------------

add_to_cart_rate = added_to_cart / total_sessions * 100

checkout_rate = checkout_started / total_sessions * 100

purchase_rate = purchase_completed / total_sessions * 100

# Calculate stage-to-stage conversion rates
cart_to_checkout = (
    checkout_started / added_to_cart * 100
    if added_to_cart > 0 else 0
)

checkout_to_purchase = (
    purchase_completed / checkout_started * 100
    if checkout_started > 0 else 0
)

# ------------------------------------------------------------
# 9. DISPLAY BUSINESS INSIGHTS
# ------------------------------------------------------------

print("\n========== KEY CUSTOMER FUNNEL INSIGHTS ==========")

print("Total Sessions:", total_sessions)

print(
    "Add to Cart Rate:",
    round(add_to_cart_rate, 2), "%"
)

print(
    "Checkout Rate (of all sessions):",
    round(checkout_rate, 2), "%"
)

print(
    "Purchase Completion Rate (of all sessions):",
    round(purchase_rate, 2), "%"
)

print(
    "Cart to Checkout Conversion:",
    round(cart_to_checkout, 2), "%"
)

print(
    "Checkout to Purchase Conversion:",
    round(checkout_to_purchase, 2), "%"
)

# ------------------------------------------------------------
# 10. VISUALIZATION 1: CUSTOMER SESSION FUNNEL
# ------------------------------------------------------------

plt.figure(figsize=(12, 7))

bars = plt.barh(
    funnel_data["FUNNEL_STAGE"],
    funnel_data["TOTAL_SESSIONS"]
)

plt.title(
    "E-Commerce Customer Session Funnel",
    fontsize=17,
    fontweight="bold"
)

plt.xlabel("Number of Sessions")
plt.ylabel("Customer Journey Stage")

plt.gca().invert_yaxis()

# Display values and percentages on bars
for index, bar in enumerate(bars):
    value = bar.get_width()
    percentage = funnel_data.iloc[index]["CONVERSION_RATE"]

    plt.text(
        value,
        bar.get_y() + bar.get_height() / 2,
        f"  {value:,.0f} ({percentage:.2f}%)",
        va="center",
        fontsize=10
    )

plt.grid(axis="x", linestyle="--", alpha=0.4)
plt.tight_layout()

plt.savefig(
    os.path.join(
        OUTPUT_PATH,
        "14_customer_session_funnel.png"
    ),
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# ------------------------------------------------------------
# 11. VISUALIZATION 2: CUSTOMER FUNNEL CONVERSION RATES
# ------------------------------------------------------------

plt.figure(figsize=(12, 6))

bars = plt.bar(
    funnel_data["FUNNEL_STAGE"],
    funnel_data["CONVERSION_RATE"]
)

plt.title(
    "Customer Funnel Conversion Rate",
    fontsize=17,
    fontweight="bold"
)

plt.xlabel("Customer Journey Stage")
plt.ylabel("Conversion Rate (%)")

plt.xticks(rotation=20)
plt.ylim(0, 110)

for bar in bars:
    value = bar.get_height()

    plt.text(
        bar.get_x() + bar.get_width() / 2,
        value,
        f"{value:.2f}%",
        ha="center",
        va="bottom",
        fontsize=10
    )

plt.grid(axis="y", linestyle="--", alpha=0.4)
plt.tight_layout()

plt.savefig(
    os.path.join(
        OUTPUT_PATH,
        "15_customer_funnel_conversion_rate.png"
    ),
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# ------------------------------------------------------------
# 12. SAVE FUNNEL DATA TO CSV
# ------------------------------------------------------------

funnel_csv_path = os.path.join(
    OUTPUT_PATH,
    "customer_session_funnel_summary.csv"
)

funnel_data.to_csv(
    funnel_csv_path,
    index=False
)

# ------------------------------------------------------------
# 13. FINAL OUTPUT
# ------------------------------------------------------------

print("\n========== FILES SAVED SUCCESSFULLY ==========")

print("14_customer_session_funnel.png")
print("15_customer_funnel_conversion_rate.png")
print("customer_session_funnel_summary.csv")

print("\nEND OF STEP 30")
