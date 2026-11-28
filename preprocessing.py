
import pandas as pd
import os

# Load dataset
file_path = "dataset/india_rainfall.csv"

if not os.path.exists(file_path):
    raise FileNotFoundError("Rainfall dataset not found!")

df = pd.read_csv(file_path)

print("Original Dataset Shape:", df.shape)

# 1. Remove duplicate records
df = df.drop_duplicates()

print("\nAfter Removing Duplicates:")
print(df.shape)

# 2. Remove extra spaces from column names
df.columns = df.columns.str.strip()

# 3. Replace blank strings with missing values
df = df.replace(r"^\s*$", pd.NA, regex=True)

# 4. Display missing values
print("\nMissing Values:")
print(df.isnull().sum())

# 5. Identify numeric columns
for column in df.columns:
    if column != "Year":
        df[column] = pd.to_numeric(df[column], errors="coerce")

# 6. Remove rows without a year
df = df.dropna(subset=["Year"])

# 7. Convert Year into integer
df["Year"] = df["Year"].astype(int)

# 8. Check dataset statistics
print("\nDataset Statistics:")
print(df.describe())

# 9. Save cleaned dataset
os.makedirs("dataset", exist_ok=True)

df.to_csv(
    "dataset/cleaned_rainfall.csv",
    index=False
)

print("\nCleaned Dataset Saved Successfully!")

print("\nFinal Dataset Shape:", df.shape)
print("\nCleaned Dataset Preview:")
print(df.head())
