
import pandas as pd
import matplotlib.pyplot as plt
import os

# =====================================================
# 1. PROJECT PATHS
# =====================================================

BASE_PATH = r"D:\Ecommerce_Customer_Sales_Marketing_Analytics"
DATA_PATH = os.path.join(BASE_PATH, "dataset")
OUTPUT_PATH = os.path.join(BASE_PATH, "visualizations")

os.makedirs(OUTPUT_PATH, exist_ok=True)


# =====================================================
# 2. LOAD SHIPPING DATASET
# =====================================================

shipping = pd.read_csv(
    os.path.join(DATA_PATH, "SHIPPING.csv")
)

print("Shipping Dataset:", shipping.shape)


# =====================================================
# 3. DATA VALIDATION
# =====================================================

required_columns = [
    "SHIPPING_ID",
    "CARRIER",
    "SHIP_DATE",
    "DELIVERY_DATE",
    "SHIPPING_COST",
    "SHIPPING_STATUS"
]

for column in required_columns:
    if column not in shipping.columns:
        raise ValueError(f"Missing column: {column}")

print("\nMissing Values Before Cleaning:")
print(shipping[required_columns].isnull().sum())


# =====================================================
# 4. DATA CLEANING AND DATE CONVERSION
# =====================================================

# Dataset dates are in YYYY-MM-DD format.
# Explicit format avoids incorrect day/month interpretation.

shipping["SHIP_DATE"] = pd.to_datetime(
    shipping["SHIP_DATE"],
    format="%Y-%m-%d",
    errors="coerce"
)

shipping["DELIVERY_DATE"] = pd.to_datetime(
    shipping["DELIVERY_DATE"],
    format="%Y-%m-%d",
    errors="coerce"
)

# Convert shipping cost into numeric format
shipping["SHIPPING_COST"] = pd.to_numeric(
    shipping["SHIPPING_COST"],
    errors="coerce"
)

# Clean text columns
shipping["CARRIER"] = shipping["CARRIER"].str.strip()

shipping["SHIPPING_STATUS"] = (
    shipping["SHIPPING_STATUS"].str.strip()
)

# Calculate delivery duration
shipping["DELIVERY_DAYS"] = (
    shipping["DELIVERY_DATE"] - shipping["SHIP_DATE"]
).dt.days

# Validate delivery duration
negative_delivery_days = (
    shipping["DELIVERY_DAYS"] < 0
).sum()

print("\nNegative Delivery Duration Records:",
      negative_delivery_days)


# =====================================================
# 5. OVERALL SHIPPING PERFORMANCE
# =====================================================

total_shipments = len(shipping)

delivered = (
    shipping["SHIPPING_STATUS"] == "Delivered"
).sum()

cancelled = (
    shipping["SHIPPING_STATUS"] == "Cancelled"
).sum()

in_transit = (
    shipping["SHIPPING_STATUS"] == "In Transit"
).sum()

processing = (
    shipping["SHIPPING_STATUS"] == "Processing"
).sum()

total_shipping_cost = shipping["SHIPPING_COST"].sum()

# Average duration only for delivered shipments
# and valid non-negative delivery dates
delivered_shipments = shipping[
    (shipping["SHIPPING_STATUS"] == "Delivered")
    & (shipping["DELIVERY_DAYS"] >= 0)
]

average_delivery_days = delivered_shipments[
    "DELIVERY_DAYS"
].mean()

delivery_rate = (
    delivered / total_shipments * 100
    if total_shipments else 0
)

print("\n========== SHIPPING SUMMARY ==========")

print("Total Shipments:", total_shipments)
print("Delivered Shipments:", delivered)
print("Cancelled Shipments:", cancelled)
print("In Transit Shipments:", in_transit)
print("Processing Shipments:", processing)

print("Delivery Rate:", round(delivery_rate, 2), "%")

print("Total Shipping Cost: ₹",
      round(total_shipping_cost, 2))

print("Average Delivery Duration:",
      round(average_delivery_days, 2), "days")


# =====================================================
# 6. SHIPPING STATUS DISTRIBUTION
# =====================================================

status_summary = (
    shipping.groupby("SHIPPING_STATUS")
    .agg(
        TOTAL_SHIPMENTS=("SHIPPING_ID", "count"),
        TOTAL_SHIPPING_COST=("SHIPPING_COST", "sum")
    )
    .reset_index()
)

status_summary["SHIPMENT_PERCENTAGE"] = (
    status_summary["TOTAL_SHIPMENTS"]
    / status_summary["TOTAL_SHIPMENTS"].sum()
    * 100
)

print("\n========== SHIPPING STATUS DISTRIBUTION ==========")

print(
    status_summary.round(2).to_string(index=False)
)


# =====================================================
# 7. CARRIER PERFORMANCE ANALYSIS
# =====================================================

carrier_summary = (
    shipping.groupby("CARRIER")
    .agg(
        TOTAL_SHIPMENTS=("SHIPPING_ID", "count"),

        DELIVERED_SHIPMENTS=(
            "SHIPPING_STATUS",
            lambda x: (x == "Delivered").sum()
        ),

        CANCELLED_SHIPMENTS=(
            "SHIPPING_STATUS",
            lambda x: (x == "Cancelled").sum()
        ),

        TOTAL_SHIPPING_COST=("SHIPPING_COST", "sum"),

        AVG_DELIVERY_DAYS=("DELIVERY_DAYS", "mean")
    )
    .reset_index()
)

# Calculate delivery success rate
carrier_summary["DELIVERY_SUCCESS_RATE"] = (
    carrier_summary["DELIVERED_SHIPMENTS"]
    / carrier_summary["TOTAL_SHIPMENTS"]
    * 100
)

print("\n========== CARRIER PERFORMANCE ==========")

print(
    carrier_summary.round(2).to_string(index=False)
)


# =====================================================
# 8. BEST PERFORMING CARRIER
# =====================================================

best_delivery_carrier = carrier_summary.loc[
    carrier_summary["DELIVERY_SUCCESS_RATE"].idxmax()
]

fastest_carrier = carrier_summary.loc[
    carrier_summary["AVG_DELIVERY_DAYS"].idxmin()
]

lowest_cost_carrier = carrier_summary.loc[
    carrier_summary["TOTAL_SHIPPING_COST"].idxmin()
]

print("\n========== CARRIER INSIGHTS ==========")

print(
    "Highest Delivery Success Rate:",
    best_delivery_carrier["CARRIER"],
    round(best_delivery_carrier["DELIVERY_SUCCESS_RATE"], 2),
    "%"
)

print(
    "Fastest Average Delivery:",
    fastest_carrier["CARRIER"],
    round(fastest_carrier["AVG_DELIVERY_DAYS"], 2),
    "days"
)

print(
    "Lowest Total Shipping Cost:",
    lowest_cost_carrier["CARRIER"],
    "₹",
    round(lowest_cost_carrier["TOTAL_SHIPPING_COST"], 2)
)


# =====================================================
# 9. CHART 1 - SHIPPING STATUS DISTRIBUTION
# =====================================================

plt.figure(figsize=(9, 6))

plt.pie(
    status_summary["TOTAL_SHIPMENTS"],
    labels=status_summary["SHIPPING_STATUS"],
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Shipping Status Distribution")
plt.tight_layout()

plt.savefig(
    os.path.join(
        OUTPUT_PATH,
        "28_shipping_status_distribution.png"
    ),
    dpi=300
)

plt.show()
plt.close()


# =====================================================
# 10. CHART 2 - AVERAGE DELIVERY TIME BY CARRIER
# =====================================================

plt.figure(figsize=(10, 6))

plt.bar(
    carrier_summary["CARRIER"],
    carrier_summary["AVG_DELIVERY_DAYS"]
)

plt.title("Average Delivery Time by Carrier")
plt.xlabel("Carrier")
plt.ylabel("Average Delivery Days")
plt.xticks(rotation=20)

plt.tight_layout()

plt.savefig(
    os.path.join(
        OUTPUT_PATH,
        "29_average_delivery_by_carrier.png"
    ),
    dpi=300
)

plt.show()
plt.close()


# =====================================================
# 11. CHART 3 - SHIPPING COST BY CARRIER
# =====================================================

plt.figure(figsize=(10, 6))

plt.bar(
    carrier_summary["CARRIER"],
    carrier_summary["TOTAL_SHIPPING_COST"]
)

plt.title("Total Shipping Cost by Carrier")
plt.xlabel("Carrier")
plt.ylabel("Shipping Cost (₹)")
plt.xticks(rotation=20)

plt.tight_layout()

plt.savefig(
    os.path.join(
        OUTPUT_PATH,
        "30_shipping_cost_by_carrier.png"
    ),
    dpi=300
)

plt.show()
plt.close()


# =====================================================
# 12. CHART 4 - DELIVERY SUCCESS RATE BY CARRIER
# =====================================================

plt.figure(figsize=(10, 6))

plt.bar(
    carrier_summary["CARRIER"],
    carrier_summary["DELIVERY_SUCCESS_RATE"]
)

plt.title("Delivery Success Rate by Carrier")
plt.xlabel("Carrier")
plt.ylabel("Delivery Success Rate (%)")

plt.ylim(0, 100)
plt.xticks(rotation=20)

plt.tight_layout()

plt.savefig(
    os.path.join(
        OUTPUT_PATH,
        "31_delivery_success_by_carrier.png"
    ),
    dpi=300
)

plt.show()
plt.close()


# =====================================================
# 13. EXPORT CSV REPORTS
# =====================================================

status_summary.to_csv(
    os.path.join(
        OUTPUT_PATH,
        "shipping_status_summary.csv"
    ),
    index=False
)

carrier_summary.to_csv(
    os.path.join(
        OUTPUT_PATH,
        "carrier_performance_summary.csv"
    ),
    index=False
)

shipping.to_csv(
    os.path.join(
        OUTPUT_PATH,
        "shipping_analysis_details.csv"
    ),
    index=False
)


# =====================================================
# 14. FINAL SUMMARY
# =====================================================

print("\n========== VISUALIZATION COMPLETED ==========")

print("28_shipping_status_distribution.png")
print("29_average_delivery_by_carrier.png")
print("30_shipping_cost_by_carrier.png")
print("31_delivery_success_by_carrier.png")

print("\nCSV reports saved successfully!")

print("\nSTEP 35 COMPLETED SUCCESSFULLY!")
