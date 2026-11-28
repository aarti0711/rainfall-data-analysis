
import pandas as pd
import os

# ==========================================
# 1. LOAD DATASET
# ==========================================

df = pd.read_csv("dataset/cleaned_rainfall.csv")
df.columns = df.columns.str.strip()

required = [
    "Year", "Month", "Day",
    "Latitude", "Longitude", "Rainfall_mm"
]

for col in required:
    if col not in df.columns:
        raise ValueError(f"Missing column: {col}")

# Convert numeric columns
for col in required:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df = df.dropna(subset=required).copy()

# Create date
df["Date"] = pd.to_datetime(
    dict(
        year=df["Year"],
        month=df["Month"],
        day=df["Day"]
    ),
    errors="coerce"
)

df = df.dropna(subset=["Date"])

# ==========================================
# 2. MAP COORDINATES TO CITY NAMES
# ==========================================

city_mapping = {
    (23.0225, 72.5714): "Ahmedabad",
    (12.9716, 77.5946): "Bengaluru",
    (23.2599, 77.4126): "Bhopal",
    (20.2961, 85.8245): "Bhubaneswar",
    (13.0827, 80.2707): "Chennai",
    (30.3165, 78.0322): "Dehradun",
    (28.6139, 77.2090): "Delhi",
    (26.1445, 91.7362): "Guwahati",
    (17.3850, 78.4867): "Hyderabad",
    (26.9124, 75.7873): "Jaipur",
    (22.5726, 88.3639): "Kolkata",
    (26.8467, 80.9462): "Lucknow",
    (19.0760, 72.8777): "Mumbai",
    (21.1458, 79.0882): "Nagpur",
    (25.5941, 85.1376): "Patna",
    (18.5204, 73.8567): "Pune",
    (23.3441, 85.3096): "Ranchi",
    (31.1048, 77.1734): "Shimla",
    (34.0837, 74.7973): "Srinagar",
    (8.5241, 76.9366): "Thiruvananthapuram"
}

df["Coordinate"] = list(zip(
    df["Latitude"].round(4),
    df["Longitude"].round(4)
))

df["Location"] = df["Coordinate"].map(city_mapping)

# Check unmapped coordinates
if df["Location"].isna().any():
    print("Warning: Some coordinates were not mapped.")
    print(df.loc[df["Location"].isna(),
                 ["Latitude", "Longitude"]].drop_duplicates())

df = df.dropna(subset=["Location"]).copy()
df.drop(columns=["Coordinate"], inplace=True)

# Create month names
df["Month_Name"] = df["Date"].dt.month_name()

# ==========================================
# 3. CREATE SEASONS
# ==========================================

def get_season(month):

    if month in [12, 1, 2]:
        return "Winter"

    elif month in [3, 4, 5]:
        return "Summer"

    elif month in [6, 7, 8, 9]:
        return "Monsoon"

    else:
        return "Post-Monsoon"


df["Season"] = df["Month"].apply(get_season)

os.makedirs("reports", exist_ok=True)

# ==========================================
# 4. YEARLY RAINFALL ANALYSIS
# ==========================================

yearly = (
    df.groupby(["Location", "Year"])["Rainfall_mm"]
    .sum()
    .reset_index(name="Annual_Rainfall")
)

yearly_average = (
    yearly.groupby("Year")["Annual_Rainfall"]
    .mean()
)

print("\n===== YEARLY RAINFALL ANALYSIS =====")

print(yearly_average.round(2))

print("\nHighest rainfall year across cities:")
print(yearly_average.idxmax())

print("\nLowest rainfall year across cities:")
print(yearly_average.idxmin())

# ==========================================
# 5. MONTHLY RAINFALL ANALYSIS
# ==========================================

monthly = (
    df.groupby(
        ["Location", "Year", "Month", "Month_Name"]
    )["Rainfall_mm"]
    .sum()
    .reset_index(name="Monthly_Rainfall")
)

monthly_average = (
    monthly.groupby("Month_Name")["Monthly_Rainfall"]
    .mean()
)

month_order = [
    "January", "February", "March", "April",
    "May", "June", "July", "August",
    "September", "October", "November", "December"
]

monthly_average = monthly_average.reindex(month_order)

print("\n===== MONTHLY RAINFALL ANALYSIS =====")

print(monthly_average.round(2))

print("\nWettest month across cities:")
print(monthly_average.idxmax())

print("\nDriest month across cities:")
print(monthly_average.idxmin())

# ==========================================
# 6. CITY-WISE RAINFALL ANALYSIS
# ==========================================

city_average = (
    yearly.groupby("Location")["Annual_Rainfall"]
    .mean()
    .sort_values(ascending=False)
)

print("\n===== CITY-WISE AVERAGE ANNUAL RAINFALL =====")

print(city_average.round(2))

print("\nHighest rainfall city:")
print(city_average.idxmax())

print("\nLowest rainfall city:")
print(city_average.idxmin())

# ==========================================
# 7. TOP 5 CITIES
# ==========================================

print("\n===== TOP 5 CITIES =====")

print(city_average.head(5).round(2))

# ==========================================
# 8. AHMEDABAD HIGHEST RAINFALL MONTH
# ==========================================

ahmedabad = df[df["Location"] == "Ahmedabad"]

ahmedabad_monthly = (
    ahmedabad.groupby("Month")["Rainfall_mm"]
    .sum()
    .sort_values(ascending=False)
)

print("\n===== AHMEDABAD WETTEST MONTH =====")

wettest_month = ahmedabad_monthly.idxmax()

print("Month:", pd.Timestamp(
    month=wettest_month, day=1, year=2000
).month_name())

print("Total rainfall:",
      round(ahmedabad_monthly.max(), 2), "mm")

# ==========================================
# 9. MUMBAI VS AHMEDABAD
# ==========================================

print("\n===== MUMBAI VS AHMEDABAD =====")

comparison = city_average.loc[
    ["Mumbai", "Ahmedabad"]
]

print(comparison.round(2))

# ==========================================
# 10. TOTAL MONSOON RAINFALL
# ==========================================

monsoon = df[df["Season"] == "Monsoon"]

monsoon_total = monsoon["Rainfall_mm"].sum()

print("\n===== TOTAL MONSOON RAINFALL =====")

print(round(monsoon_total, 2), "mm")

# City-wise monsoon rainfall
monsoon_city = (
    monsoon.groupby("Location")["Rainfall_mm"]
    .sum()
    .sort_values(ascending=False)
)

print("\nMonsoon rainfall by city:")
print(monsoon_city.round(2))

# ==========================================
# 11. DELHI HIGHEST RAINFALL YEAR
# ==========================================

delhi = yearly[yearly["Location"] == "Delhi"]

highest_delhi = delhi.loc[
    delhi["Annual_Rainfall"].idxmax()
]

print("\n===== DELHI HIGHEST RAINFALL YEAR =====")

print("Year:", int(highest_delhi["Year"]))
print("Rainfall:",
      round(highest_delhi["Annual_Rainfall"], 2), "mm")

# ==========================================
# 12. SEASONAL RAINFALL ANALYSIS
# ==========================================

seasonal = (
    df.groupby(["Location", "Year", "Season"])
    ["Rainfall_mm"]
    .sum()
    .reset_index(name="Seasonal_Rainfall")
)

seasonal_average = (
    seasonal.groupby("Season")["Seasonal_Rainfall"]
    .mean()
)

print("\n===== SEASONAL RAINFALL =====")

print(seasonal_average.round(2))

# ==========================================
# 13. SAVE REPORTS
# ==========================================

yearly.to_csv(
    "reports/yearly_summary.csv",
    index=False
)

monthly.to_csv(
    "reports/monthly_summary.csv",
    index=False
)

city_average.to_csv(
    "reports/city_summary.csv"
)

seasonal.to_csv(
    "reports/seasonal_summary.csv",
    index=False
)

monsoon_city.to_csv(
    "reports/monsoon_city_summary.csv"
)

city_average.head(5).to_csv(
    "reports/top_5_cities.csv"
)

print("\nAll rainfall analysis reports generated successfully!")
