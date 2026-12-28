
import pandas as pd

# Define the dataset folder
DATASET_PATH = r"D:\Ecommerce_Customer_Sales_Marketing_Analytics\dataset"

# Load marketing campaign data
campaigns = pd.read_csv(
    DATASET_PATH + r"\MARKETING_CAMPAIGNS.csv"
)

# Group campaign interaction records by marketing channel
marketing_analysis = campaigns.groupby(
    "MARKETING_CHANNEL"
).agg(
    TOTAL_RECORDS=("CAMPAIGN_ID", "count"),
    TOTAL_IMPRESSIONS=("IMPRESSIONS", "sum"),
    TOTAL_CLICKS=("CLICKS", "sum"),
    TOTAL_CONVERSIONS=("CONVERSIONS", "sum"),
    TOTAL_MARKETING_COST=("CAMPAIGN_COST", "sum")
).reset_index()

# Calculate Click-Through Rate (CTR)
# CTR = Clicks / Impressions * 100
marketing_analysis["CTR"] = (
    marketing_analysis["TOTAL_CLICKS"]
    / marketing_analysis["TOTAL_IMPRESSIONS"]
) * 100

# Calculate Conversion Rate
# Conversion Rate = Conversions / Clicks * 100
marketing_analysis["CONVERSION_RATE"] = (
    marketing_analysis["TOTAL_CONVERSIONS"]
    / marketing_analysis["TOTAL_CLICKS"]
) * 100

# Calculate Cost Per Conversion
# Lower cost per conversion generally indicates better cost efficiency
marketing_analysis["COST_PER_CONVERSION"] = (
    marketing_analysis["TOTAL_MARKETING_COST"]
    / marketing_analysis["TOTAL_CONVERSIONS"]
)

# Sort channels by total conversions, highest first
marketing_analysis = marketing_analysis.sort_values(
    by="TOTAL_CONVERSIONS",
    ascending=False
)

# Display the final marketing performance report
print("\n========== MARKETING CAMPAIGN PERFORMANCE ==========\n")

print(marketing_analysis.round(2).to_string(index=False))
