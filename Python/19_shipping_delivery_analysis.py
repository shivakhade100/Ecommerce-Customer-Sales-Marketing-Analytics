
import pandas as pd

# Set dataset folder
DATASET_PATH = r"D:\Ecommerce_Customer_Sales_Marketing_Analytics\dataset"

# Load shipping dataset
shipping = pd.read_csv(
    DATASET_PATH + r"\SHIPPING.csv"
)

# Convert shipping dates into datetime format
shipping["SHIP_DATE"] = pd.to_datetime(
    shipping["SHIP_DATE"], errors="coerce"
)

shipping["DELIVERY_DATE"] = pd.to_datetime(
    shipping["DELIVERY_DATE"], errors="coerce"
)

# Calculate delivery duration in days
# Missing delivery dates remain NaN for undelivered shipments
shipping["DELIVERY_DAYS"] = (
    shipping["DELIVERY_DATE"] - shipping["SHIP_DATE"]
).dt.days

# 1. Overall shipping KPIs
print("\n========== OVERALL SHIPPING ANALYSIS ==========\n")

print("Total Shipments:", len(shipping))
print("Delivered Shipments:",
      (shipping["SHIPPING_STATUS"] == "Delivered").sum())
print("Cancelled Shipments:",
      (shipping["SHIPPING_STATUS"] == "Cancelled").sum())
print("In Transit Shipments:",
      (shipping["SHIPPING_STATUS"] == "In Transit").sum())
print("Processing Shipments:",
      (shipping["SHIPPING_STATUS"] == "Processing").sum())

print("Total Shipping Cost:",
      round(shipping["SHIPPING_COST"].sum(), 2))

print("Average Delivery Days:",
      round(
          shipping.loc[
              shipping["SHIPPING_STATUS"] == "Delivered",
              "DELIVERY_DAYS"
          ].mean(), 2
      ))

# 2. Shipment status analysis
status_analysis = shipping.groupby("SHIPPING_STATUS").agg(
    TOTAL_SHIPMENTS=("SHIPPING_ID", "count"),
    TOTAL_SHIPPING_COST=("SHIPPING_COST", "sum"),
    AVG_DELIVERY_DAYS=("DELIVERY_DAYS", "mean")
).reset_index()

status_analysis["SHIPMENT_PERCENTAGE"] = (
    status_analysis["TOTAL_SHIPMENTS"] / len(shipping) * 100
)

print("\n========== SHIPMENT STATUS ANALYSIS ==========\n")
print(status_analysis.round(2).to_string(index=False))

# 3. Carrier-wise shipping performance
carrier_analysis = shipping.groupby("CARRIER").agg(
    TOTAL_SHIPMENTS=("SHIPPING_ID", "count"),
    DELIVERED=("SHIPPING_STATUS", lambda x: (x == "Delivered").sum()),
    CANCELLED=("SHIPPING_STATUS", lambda x: (x == "Cancelled").sum()),
    TOTAL_SHIPPING_COST=("SHIPPING_COST", "sum"),
    AVG_DELIVERY_DAYS=("DELIVERY_DAYS", "mean")
).reset_index()

# Calculate delivered shipments as a percentage of all shipments
carrier_analysis["DELIVERY_SUCCESS_RATE"] = (
    carrier_analysis["DELIVERED"]
    / carrier_analysis["TOTAL_SHIPMENTS"] * 100
)

carrier_analysis = carrier_analysis.sort_values(
    "DELIVERY_SUCCESS_RATE", ascending=False
)

print("\n========== CARRIER-WISE PERFORMANCE ==========\n")
print(carrier_analysis.round(2).to_string(index=False))
