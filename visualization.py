
import pandas as pd
import matplotlib.pyplot as plt
import os

# ==========================================
# 1. LOAD DATASET
# ==========================================

df = pd.read_csv("dataset/cleaned_rainfall.csv")

df["Year"] = pd.to_numeric(df["Year"], errors="coerce")
df["Month"] = pd.to_numeric(df["Month"], errors="coerce")
df["Rainfall_mm"] = pd.to_numeric(
    df["Rainfall_mm"], errors="coerce"
)

df = df.dropna(
    subset=["Year", "Month", "Rainfall_mm", "Location"]
).copy()

df["Year"] = df["Year"].astype(int)
df["Month"] = df["Month"].astype(int)

os.makedirs("output", exist_ok=True)

# Month order
month_order = [
    "January", "February", "March", "April",
    "May", "June", "July", "August",
    "September", "October", "November", "December"
]

# ==========================================
# 2. CITY-WISE ANNUAL RAINFALL
# ==========================================

yearly = (
    df.groupby(["Location", "Year"])["Rainfall_mm"]
    .sum()
    .reset_index(name="Annual_Rainfall")
)

city_average = (
    yearly.groupby("Location")["Annual_Rainfall"]
    .mean()
    .sort_values(ascending=False)
)

# ==========================================
# CHART 1: TOP 5 RAINFALL CITIES
# ==========================================

top5 = city_average.head(5)

plt.figure(figsize=(10, 6))

plt.barh(top5.index, top5.values)

plt.title("Top 5 Cities - Average Annual Rainfall")
plt.xlabel("Average Annual Rainfall (mm)")
plt.ylabel("City")

plt.gca().invert_yaxis()
plt.tight_layout()

plt.savefig("output/top_5_cities.png")
plt.show()

# ==========================================
# CHART 2: ALL CITY AVERAGE RAINFALL
# ==========================================

plt.figure(figsize=(12, 7))

plt.bar(
    city_average.index,
    city_average.values
)

plt.title("Average Annual Rainfall by City")
plt.xlabel("City")
plt.ylabel("Average Annual Rainfall (mm)")

plt.xticks(rotation=75)
plt.tight_layout()

plt.savefig("output/city_average_rainfall.png")
plt.show()

# ==========================================
# CHART 3: AHMEDABAD MONTHLY RAINFALL
# ==========================================

ahmedabad = df[df["Location"] == "Ahmedabad"].copy()

ahmedabad["Month_Name"] = pd.to_datetime(
    ahmedabad["Month"], format="%m"
).dt.month_name()

ahmedabad_monthly = (
    ahmedabad.groupby(["Year", "Month_Name"])["Rainfall_mm"]
    .sum()
    .reset_index()
)

ahmedabad_average = (
    ahmedabad_monthly.groupby("Month_Name")["Rainfall_mm"]
    .mean()
    .reindex(month_order)
)

plt.figure(figsize=(11, 6))

plt.plot(
    ahmedabad_average.index,
    ahmedabad_average.values,
    marker="o",
    linewidth=2
)

plt.title("Ahmedabad - Average Monthly Rainfall")
plt.xlabel("Month")
plt.ylabel("Average Rainfall (mm)")

plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()

plt.savefig("output/ahmedabad_monthly_rainfall.png")
plt.show()

# ==========================================
# CHART 4: MUMBAI VS AHMEDABAD
# ==========================================

comparison = city_average.loc[
    ["Mumbai", "Ahmedabad"]
]

plt.figure(figsize=(8, 6))

plt.bar(
    comparison.index,
    comparison.values
)

plt.title("Mumbai vs Ahmedabad - Annual Rainfall")
plt.xlabel("City")
plt.ylabel("Average Annual Rainfall (mm)")

plt.tight_layout()

plt.savefig("output/mumbai_vs_ahmedabad.png")
plt.show()

# ==========================================
# CHART 5: DELHI YEARLY RAINFALL
# ==========================================

delhi = yearly[yearly["Location"] == "Delhi"]

plt.figure(figsize=(10, 6))

plt.plot(
    delhi["Year"],
    delhi["Annual_Rainfall"],
    marker="o",
    linewidth=2
)

plt.title("Delhi - Yearly Rainfall Trend")
plt.xlabel("Year")
plt.ylabel("Annual Rainfall (mm)")

plt.xticks(delhi["Year"])
plt.grid(True)
plt.tight_layout()

plt.savefig("output/delhi_yearly_rainfall.png")
plt.show()

# ==========================================
# CHART 6: CITY-WISE MONSOON RAINFALL
# ==========================================

monsoon = df[df["Month"].isin([6, 7, 8, 9])]

monsoon_city = (
    monsoon.groupby("Location")["Rainfall_mm"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(12, 7))

plt.bar(
    monsoon_city.index,
    monsoon_city.values
)

plt.title("City-wise Total Monsoon Rainfall (2016-2025)")
plt.xlabel("City")
plt.ylabel("Total Monsoon Rainfall (mm)")

plt.xticks(rotation=75)
plt.tight_layout()

plt.savefig("output/monsoon_city_rainfall.png")
plt.show()

# ==========================================
# COMPLETED
# ==========================================

print("All rainfall charts generated successfully!")
print("Check the output folder.")
