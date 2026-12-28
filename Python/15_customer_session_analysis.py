
import pandas as pd

# Load customer session data
DATASET_PATH = r"D:\Ecommerce_Customer_Sales_Marketing_Analytics\dataset"

sessions = pd.read_csv(
    DATASET_PATH + r"\CUSTOMER_SESSIONS.csv"
)

# Convert Yes/No flags into consistent lowercase text
for column in ["ADDED_TO_CART", "CHECKOUT_STARTED", "PURCHASE_COMPLETED"]:
    sessions[column] = sessions[column].astype(str).str.strip().str.lower()

# Analyze customer behaviour by device
device_analysis = sessions.groupby("DEVICE_TYPE").agg(
    TOTAL_SESSIONS=("SESSION_ID", "count"),
    AVG_PAGES_VIEWED=("PAGES_VIEWED", "mean"),
    AVG_SESSION_DURATION=("SESSION_DURATION_MIN", "mean"),
    ADDED_TO_CART=("ADDED_TO_CART", lambda x: (x == "yes").sum()),
    CHECKOUT_STARTED=("CHECKOUT_STARTED", lambda x: (x == "yes").sum()),
    PURCHASES_COMPLETED=("PURCHASE_COMPLETED", lambda x: (x == "yes").sum())
).reset_index()

# Calculate behavioural rates using total sessions as denominator
device_analysis["ADD_TO_CART_RATE"] = (
    device_analysis["ADDED_TO_CART"] / device_analysis["TOTAL_SESSIONS"] * 100
)

device_analysis["CHECKOUT_RATE"] = (
    device_analysis["CHECKOUT_STARTED"] / device_analysis["TOTAL_SESSIONS"] * 100
)

device_analysis["PURCHASE_COMPLETION_RATE"] = (
    device_analysis["PURCHASES_COMPLETED"] / device_analysis["TOTAL_SESSIONS"] * 100
)

print("\n========== DEVICE BEHAVIOUR ANALYSIS ==========\n")
print(device_analysis.round(2).to_string(index=False))


# Analyze behaviour by traffic source
traffic_analysis = sessions.groupby("TRAFFIC_SOURCE").agg(
    TOTAL_SESSIONS=("SESSION_ID", "count"),
    AVG_PAGES_VIEWED=("PAGES_VIEWED", "mean"),
    AVG_SESSION_DURATION=("SESSION_DURATION_MIN", "mean"),
    ADDED_TO_CART=("ADDED_TO_CART", lambda x: (x == "yes").sum()),
    CHECKOUT_STARTED=("CHECKOUT_STARTED", lambda x: (x == "yes").sum()),
    PURCHASES_COMPLETED=("PURCHASE_COMPLETED", lambda x: (x == "yes").sum())
).reset_index()

traffic_analysis["ADD_TO_CART_RATE"] = (
    traffic_analysis["ADDED_TO_CART"] / traffic_analysis["TOTAL_SESSIONS"] * 100
)

traffic_analysis["CHECKOUT_RATE"] = (
    traffic_analysis["CHECKOUT_STARTED"] / traffic_analysis["TOTAL_SESSIONS"] * 100
)

traffic_analysis["PURCHASE_COMPLETION_RATE"] = (
    traffic_analysis["PURCHASES_COMPLETED"] / traffic_analysis["TOTAL_SESSIONS"] * 100
)

traffic_analysis = traffic_analysis.sort_values(
    by="PURCHASE_COMPLETION_RATE",
    ascending=False
)

print("\n========== TRAFFIC SOURCE ANALYSIS ==========\n")
print(traffic_analysis.round(2).to_string(index=False))


# Overall session funnel
total_sessions = len(sessions)
cart_sessions = (sessions["ADDED_TO_CART"] == "yes").sum()
checkout_sessions = (sessions["CHECKOUT_STARTED"] == "yes").sum()
purchase_sessions = (sessions["PURCHASE_COMPLETED"] == "yes").sum()

print("\n========== OVERALL SESSION FUNNEL ==========\n")
print("Total Sessions:", total_sessions)
print("Added to Cart:", cart_sessions)
print("Started Checkout:", checkout_sessions)
print("Completed Purchase:", purchase_sessions)

print("Add-to-Cart Rate:", round(cart_sessions / total_sessions * 100, 2), "%")
print("Checkout Rate:", round(checkout_sessions / total_sessions * 100, 2), "%")
print("Purchase Completion Rate:", round(purchase_sessions / total_sessions * 100, 2), "%")
