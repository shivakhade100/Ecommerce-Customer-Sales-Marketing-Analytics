
import pandas as pd

# Define the dataset folder
DATASET_PATH = r"D:\Ecommerce_Customer_Sales_Marketing_Analytics\dataset"

# Load all datasets required for the final summary
customers = pd.read_csv(DATASET_PATH + r"\CUSTOMERS.csv")
orders = pd.read_csv(DATASET_PATH + r"\ORDERS.csv")
order_items = pd.read_csv(DATASET_PATH + r"\ORDER_ITEMS.csv")
campaigns = pd.read_csv(DATASET_PATH + r"\MARKETING_CAMPAIGNS.csv")
sessions = pd.read_csv(DATASET_PATH + r"\CUSTOMER_SESSIONS.csv")
reviews = pd.read_csv(DATASET_PATH + r"\CUSTOMER_REVIEWS.csv")
returns = pd.read_csv(DATASET_PATH + r"\PRODUCT_RETURNS.csv")
inventory = pd.read_csv(DATASET_PATH + r"\INVENTORY.csv")
shipping = pd.read_csv(DATASET_PATH + r"\SHIPPING.csv")

# Convert session behaviour flags into consistent lowercase text
for column in ["ADDED_TO_CART", "CHECKOUT_STARTED", "PURCHASE_COMPLETED"]:
    sessions[column] = sessions[column].astype(str).str.strip().str.lower()


# ==================================================
# 1. SALES PERFORMANCE
# ==================================================

total_orders = orders["ORDER_ID"].nunique()
total_revenue = orders["TOTAL_AMOUNT"].sum()
unique_buyers = orders["CUSTOMER_ID"].nunique()

average_order_value = total_revenue / total_orders

print("\n========== 1. SALES PERFORMANCE ==========\n")
print("Total Orders:", total_orders)
print("Unique Purchasing Customers:", unique_buyers)
print("Total Revenue: ₹", round(total_revenue, 2))
print("Average Order Value: ₹", round(average_order_value, 2))


# ==================================================
# 2. CUSTOMER BEHAVIOUR
# ==================================================

customer_orders = orders.groupby("CUSTOMER_ID").agg(
    TOTAL_ORDERS=("ORDER_ID", "nunique"),
    CUSTOMER_REVENUE=("TOTAL_AMOUNT", "sum")
)

repeat_customers = (customer_orders["TOTAL_ORDERS"] > 1).sum()
one_time_customers = (customer_orders["TOTAL_ORDERS"] == 1).sum()

repeat_customer_rate = (
    repeat_customers / len(customer_orders) * 100
)

print("\n========== 2. CUSTOMER BEHAVIOUR ==========\n")
print("Total Registered Customers:", len(customers))
print("Purchasing Customers:", len(customer_orders))
print("Repeat Customers:", repeat_customers)
print("One-Time Customers:", one_time_customers)
print("Repeat Customer Rate:", round(repeat_customer_rate, 2), "%")


# ==================================================
# 3. MARKETING PERFORMANCE
# ==================================================

marketing_summary = campaigns.groupby("MARKETING_CHANNEL").agg(
    CONVERSIONS=("CONVERSIONS", "sum"),
    MARKETING_COST=("CAMPAIGN_COST", "sum")
).reset_index()

marketing_summary["COST_PER_CONVERSION"] = (
    marketing_summary["MARKETING_COST"]
    / marketing_summary["CONVERSIONS"]
)

best_marketing_channel = marketing_summary.sort_values(
    "CONVERSIONS", ascending=False
).iloc[0]

most_cost_efficient_channel = marketing_summary.sort_values(
    "COST_PER_CONVERSION", ascending=True
).iloc[0]

print("\n========== 3. MARKETING PERFORMANCE ==========\n")
print("Highest Conversion Channel:",
      best_marketing_channel["MARKETING_CHANNEL"])
print("Highest Conversions:",
      int(best_marketing_channel["CONVERSIONS"]))

print("Lowest Cost Per Conversion Channel:",
      most_cost_efficient_channel["MARKETING_CHANNEL"])
print("Cost Per Conversion: ₹",
      round(most_cost_efficient_channel["COST_PER_CONVERSION"], 2))


# ==================================================
# 4. WEBSITE SESSION FUNNEL
# ==================================================

total_sessions = len(sessions)

cart_sessions = (
    sessions["ADDED_TO_CART"] == "yes"
).sum()

checkout_sessions = (
    sessions["CHECKOUT_STARTED"] == "yes"
).sum()

purchase_sessions = (
    sessions["PURCHASE_COMPLETED"] == "yes"
).sum()

print("\n========== 4. WEBSITE SESSION FUNNEL ==========\n")
print("Total Sessions:", total_sessions)
print("Added to Cart:", cart_sessions)
print("Started Checkout:", checkout_sessions)
print("Completed Purchase:", purchase_sessions)

print("Add-to-Cart Rate:",
      round(cart_sessions / total_sessions * 100, 2), "%")

print("Checkout Rate:",
      round(checkout_sessions / total_sessions * 100, 2), "%")

print("Purchase Completion Rate:",
      round(purchase_sessions / total_sessions * 100, 2), "%")


# ==================================================
# 5. CUSTOMER REVIEW ANALYSIS
# ==================================================

total_reviews = len(reviews)
average_rating = reviews["RATING"].mean()

print("\n========== 5. CUSTOMER REVIEWS ==========\n")
print("Total Reviews:", total_reviews)
print("Average Customer Rating:", round(average_rating, 2), "/ 5")


# ==================================================
# 6. PRODUCT RETURN ANALYSIS
# ==================================================

total_returns = returns["ORDER_ITEM_ID"].nunique()
total_order_items = order_items["ORDER_ITEM_ID"].nunique()

return_rate = total_returns / total_order_items * 100
total_refunds = returns["REFUND_AMOUNT"].sum()

print("\n========== 6. PRODUCT RETURNS ==========\n")
print("Total Purchased Order Items:", total_order_items)
print("Unique Returned Order Items:", total_returns)
print("Order Item Return Rate:", round(return_rate, 2), "%")
print("Total Refund Amount: ₹", round(total_refunds, 2))


# ==================================================
# 7. INVENTORY PERFORMANCE
# ==================================================

total_stock = inventory["STOCK_QUANTITY"].sum()

low_stock = (
    inventory["INVENTORY_STATUS"] == "Low Stock"
).sum()

out_of_stock = (
    inventory["INVENTORY_STATUS"] == "Out of Stock"
).sum()

print("\n========== 7. INVENTORY PERFORMANCE ==========\n")
print("Unique Products:", inventory["PRODUCT_ID"].nunique())
print("Total Stock Quantity:", total_stock)
print("Low Stock Records:", low_stock)
print("Out of Stock Records:", out_of_stock)


# ==================================================
# 8. SHIPPING PERFORMANCE
# ==================================================

total_shipments = len(shipping)

delivered = (
    shipping["SHIPPING_STATUS"] == "Delivered"
).sum()

cancelled = (
    shipping["SHIPPING_STATUS"] == "Cancelled"
).sum()

# Convert dates and calculate delivery days
shipping["SHIP_DATE"] = pd.to_datetime(
    shipping["SHIP_DATE"], errors="coerce"
)

shipping["DELIVERY_DATE"] = pd.to_datetime(
    shipping["DELIVERY_DATE"], errors="coerce"
)

shipping["DELIVERY_DAYS"] = (
    shipping["DELIVERY_DATE"] - shipping["SHIP_DATE"]
).dt.days

average_delivery_days = shipping.loc[
    shipping["SHIPPING_STATUS"] == "Delivered",
    "DELIVERY_DAYS"
].mean()

delivery_rate = delivered / total_shipments * 100

print("\n========== 8. SHIPPING PERFORMANCE ==========\n")
print("Total Shipments:", total_shipments)
print("Delivered Shipments:", delivered)
print("Cancelled Shipments:", cancelled)
print("Delivery Rate:", round(delivery_rate, 2), "%")
print("Average Delivery Days:", round(average_delivery_days, 2))


# ==================================================
# FINAL PROJECT SUMMARY
# ==================================================

print("\n========== FINAL PROJECT SUMMARY ==========\n")
print("E-Commerce Customer, Sales & Marketing Analytics")
print("Python Exploratory Data Analysis Completed Successfully")
print("Total Datasets Analyzed: 9")
print("Total Source Records: 832109")
print("Major Business Areas Analyzed: 8")
print("\nEND OF REPORT")
