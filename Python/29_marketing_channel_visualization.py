
# ============================================================
# STEP 29: MARKETING CHANNEL PERFORMANCE VISUALIZATION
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

# Create output folder if it does not exist
os.makedirs(OUTPUT_PATH, exist_ok=True)

# ------------------------------------------------------------
# 2. LOAD MARKETING DATASET
# ------------------------------------------------------------

marketing = pd.read_csv(
    os.path.join(DATASET_PATH, "MARKETING_CAMPAIGNS.csv")
)

print("Marketing dataset loaded successfully!")
print("Total records:", len(marketing))

# ------------------------------------------------------------
# 3. CHECK REQUIRED COLUMNS
# ------------------------------------------------------------

required_columns = [
    "MARKETING_CHANNEL",
    "CAMPAIGN_COST",
    "IMPRESSIONS",
    "CLICKS",
    "CONVERSIONS"
]

missing_columns = [
    col for col in required_columns if col not in marketing.columns
]

if missing_columns:
    raise ValueError(f"Missing columns: {missing_columns}")

# ------------------------------------------------------------
# 4. CLEAN AND VALIDATE NUMERIC COLUMNS
# ------------------------------------------------------------

numeric_columns = [
    "CAMPAIGN_COST",
    "IMPRESSIONS",
    "CLICKS",
    "CONVERSIONS"
]

# Convert numeric columns safely
for col in numeric_columns:
    marketing[col] = pd.to_numeric(
        marketing[col],
        errors="coerce"
    )

# Check missing values
print("\nMissing values:")
print(marketing[required_columns].isnull().sum())

# Remove records with missing required values
marketing = marketing.dropna(subset=required_columns)

# ------------------------------------------------------------
# 5. CALCULATE CHANNEL-WISE PERFORMANCE
# ------------------------------------------------------------

channel_performance = (
    marketing.groupby("MARKETING_CHANNEL")
    .agg(
        TOTAL_CAMPAIGN_COST=("CAMPAIGN_COST", "sum"),
        TOTAL_IMPRESSIONS=("IMPRESSIONS", "sum"),
        TOTAL_CLICKS=("CLICKS", "sum"),
        TOTAL_CONVERSIONS=("CONVERSIONS", "sum")
    )
    .reset_index()
)

# CTR = Total clicks / Total impressions * 100
channel_performance["CTR_PERCENT"] = (
    channel_performance["TOTAL_CLICKS"]
    / channel_performance["TOTAL_IMPRESSIONS"].replace(0, float("nan"))
) * 100

# Cost per conversion = Total cost / Total conversions
channel_performance["COST_PER_CONVERSION"] = (
    channel_performance["TOTAL_CAMPAIGN_COST"]
    / channel_performance["TOTAL_CONVERSIONS"].replace(0, float("nan"))
)

# ------------------------------------------------------------
# 6. DISPLAY MARKETING PERFORMANCE SUMMARY
# ------------------------------------------------------------

print("\n========== MARKETING CHANNEL PERFORMANCE ==========")

print(
    channel_performance.to_string(
        index=False,
        formatters={
            "TOTAL_CAMPAIGN_COST": "{:,.2f}".format,
            "CTR_PERCENT": "{:.2f}%".format,
            "COST_PER_CONVERSION": "{:,.2f}".format
        }
    )
)

# ------------------------------------------------------------
# 7. IDENTIFY BEST-PERFORMING CHANNELS
# ------------------------------------------------------------

best_conversion_channel = channel_performance.loc[
    channel_performance["TOTAL_CONVERSIONS"].idxmax()
]

best_ctr_channel = channel_performance.loc[
    channel_performance["CTR_PERCENT"].idxmax()
]

valid_cpc = channel_performance.dropna(
    subset=["COST_PER_CONVERSION"]
)

best_cost_channel = valid_cpc.loc[
    valid_cpc["COST_PER_CONVERSION"].idxmin()
]

print("\n========== KEY MARKETING INSIGHTS ==========")

print(
    "Highest Conversions:",
    best_conversion_channel["MARKETING_CHANNEL"]
)

print(
    "Total Conversions:",
    int(best_conversion_channel["TOTAL_CONVERSIONS"])
)

print(
    "Highest CTR:",
    best_ctr_channel["MARKETING_CHANNEL"]
)

print(
    "CTR:",
    round(best_ctr_channel["CTR_PERCENT"], 2), "%"
)

print(
    "Lowest Cost Per Conversion:",
    best_cost_channel["MARKETING_CHANNEL"]
)

print(
    "Cost Per Conversion: ₹",
    round(best_cost_channel["COST_PER_CONVERSION"], 2)
)

# ------------------------------------------------------------
# 8. VISUALIZATION 1: TOTAL CONVERSIONS BY CHANNEL
# ------------------------------------------------------------

conversion_data = channel_performance.sort_values(
    "TOTAL_CONVERSIONS",
    ascending=False
)

plt.figure(figsize=(12, 6))

bars = plt.bar(
    conversion_data["MARKETING_CHANNEL"],
    conversion_data["TOTAL_CONVERSIONS"]
)

plt.title(
    "Total Conversions by Marketing Channel",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Marketing Channel")
plt.ylabel("Total Conversions")

plt.xticks(rotation=30)
plt.grid(axis="y", linestyle="--", alpha=0.4)

# Display conversion values above bars
for bar in bars:
    value = bar.get_height()

    plt.text(
        bar.get_x() + bar.get_width() / 2,
        value,
        f"{value:,.0f}",
        ha="center",
        va="bottom",
        fontsize=9
    )

plt.tight_layout()

plt.savefig(
    os.path.join(OUTPUT_PATH, "11_marketing_channel_conversions.png"),
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# ------------------------------------------------------------
# 9. VISUALIZATION 2: CLICK-THROUGH RATE BY CHANNEL
# ------------------------------------------------------------

ctr_data = channel_performance.sort_values(
    "CTR_PERCENT",
    ascending=False
)

plt.figure(figsize=(12, 6))

bars = plt.bar(
    ctr_data["MARKETING_CHANNEL"],
    ctr_data["CTR_PERCENT"]
)

plt.title(
    "Click-Through Rate (CTR) by Marketing Channel",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Marketing Channel")
plt.ylabel("CTR (%)")

plt.xticks(rotation=30)
plt.grid(axis="y", linestyle="--", alpha=0.4)

for bar in bars:
    value = bar.get_height()

    plt.text(
        bar.get_x() + bar.get_width() / 2,
        value,
        f"{value:.2f}%",
        ha="center",
        va="bottom",
        fontsize=9
    )

plt.tight_layout()

plt.savefig(
    os.path.join(OUTPUT_PATH, "12_marketing_channel_ctr.png"),
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# ------------------------------------------------------------
# 10. VISUALIZATION 3: COST PER CONVERSION BY CHANNEL
# ------------------------------------------------------------

cpc_data = channel_performance.sort_values(
    "COST_PER_CONVERSION",
    ascending=True
)

plt.figure(figsize=(12, 6))

bars = plt.bar(
    cpc_data["MARKETING_CHANNEL"],
    cpc_data["COST_PER_CONVERSION"]
)

plt.title(
    "Cost Per Conversion by Marketing Channel",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Marketing Channel")
plt.ylabel("Cost Per Conversion (₹)")

plt.xticks(rotation=30)
plt.grid(axis="y", linestyle="--", alpha=0.4)

for bar in bars:
    value = bar.get_height()

    plt.text(
        bar.get_x() + bar.get_width() / 2,
        value,
        f"₹{value:.2f}",
        ha="center",
        va="bottom",
        fontsize=9
    )

plt.tight_layout()

plt.savefig(
    os.path.join(OUTPUT_PATH, "13_marketing_channel_cost_per_conversion.png"),
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# ------------------------------------------------------------
# 11. FINAL OUTPUT
# ------------------------------------------------------------

print("\n========== VISUALIZATION FILES SAVED ==========")

print("11_marketing_channel_conversions.png")
print("12_marketing_channel_ctr.png")
print("13_marketing_channel_cost_per_conversion.png")

print("\nEND OF STEP 29")
