
# CodeAlpha Internship - Task 2
# Exploratory Data Analysis (EDA)

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import pearsonr
import os

# Set chart style
sns.set_theme(style="whitegrid")

# Create output folder
os.makedirs("task2_outputs", exist_ok=True)

print("=" * 50)
print("       BOOK DATA EXPLORATORY DATA ANALYSIS")
print("=" * 50)

# STEP 1: Load Dataset
df = pd.read_csv("books_data.csv", encoding="utf-8-sig")

print("\n1. DATASET LOADED SUCCESSFULLY")
print("Total Records:", len(df))
print("Total Columns:", len(df.columns))

# STEP 2: Explore Dataset
print("\n2. DATASET INFORMATION")
print("\nColumn Names:")
print(df.columns.tolist())

print("\nFirst 5 Records:")
print(df.head())

print("\nDataset Information:")
df.info()

# STEP 3: Clean Dataset
print("\n3. DATA CLEANING")

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:", df.duplicated().sum())

# Remove duplicate records
df = df.drop_duplicates().copy()

# Convert columns into correct data types
df["Book Title"] = df["Book Title"].astype(str).str.strip()

df["Price (£)"] = pd.to_numeric(
    df["Price (£)"], errors="coerce"
)

df["Rating"] = pd.to_numeric(
    df["Rating"], errors="coerce"
)

df["Availability"] = df["Availability"].fillna(
    "Unknown"
).astype(str).str.strip()

# Remove records missing important values
df = df.dropna(
    subset=["Book Title", "Price (£)", "Rating"]
).copy()

print("\nCleaned Records:", len(df))
print("Data Cleaning Completed!")

# STEP 4: Statistical Analysis
print("\n4. STATISTICAL ANALYSIS")

print("\nPrice Statistics:")
print(df["Price (£)"].describe())

print("\nAverage Book Price:",
      round(df["Price (£)"].mean(), 2))

print("Highest Book Price:",
      df["Price (£)"].max())

print("Lowest Book Price:",
      df["Price (£)"].min())

print("\nAverage Rating:",
      round(df["Rating"].mean(), 2))

print("\nRating Distribution:")
print(df["Rating"].value_counts().sort_index())

print("\nAvailability:")
print(df["Availability"].value_counts())

# STEP 5: Detect Outliers using IQR
print("\n5. OUTLIER DETECTION")

Q1 = df["Price (£)"].quantile(0.25)
Q3 = df["Price (£)"].quantile(0.75)

IQR = Q3 - Q1

lower_limit = Q1 - 1.5 * IQR
upper_limit = Q3 + 1.5 * IQR

outliers = df[
    (df["Price (£)"] < lower_limit) |
    (df["Price (£)"] > upper_limit)
]

print("Number of Price Outliers:", len(outliers))
print("Lower Limit:", round(lower_limit, 2))
print("Upper Limit:", round(upper_limit, 2))

# STEP 6: Hypothesis Testing
print("\n6. HYPOTHESIS TESTING")

print("H0: Book price and rating have no linear relationship.")
print("H1: Book price and rating have a linear relationship.")

if len(df) >= 3 and df["Price (£)"].nunique() > 1 \
        and df["Rating"].nunique() > 1:

    correlation, p_value = pearsonr(
        df["Price (£)"], df["Rating"]
    )

    print("Correlation:", round(correlation, 3))
    print("P-value:", round(p_value, 4))

    if p_value < 0.05:
        print("Result: Statistically significant relationship.")
    else:
        print("Result: No statistically significant relationship.")

else:
    print("Not enough variation to perform the test.")

# STEP 7: Data Visualization

# Graph 1: Price Distribution
plt.figure(figsize=(9, 5))
sns.histplot(df["Price (£)"], bins=20, kde=True)
plt.title("Distribution of Book Prices")
plt.xlabel("Price (£)")
plt.ylabel("Number of Books")
plt.tight_layout()
plt.savefig("task2_outputs/price_distribution.png")
plt.close()

# Graph 2: Rating Distribution
plt.figure(figsize=(8, 5))
sns.countplot(
    data=df,
    x="Rating",
    order=sorted(df["Rating"].dropna().unique())
)
plt.title("Book Rating Distribution")
plt.xlabel("Rating")
plt.ylabel("Number of Books")
plt.tight_layout()
plt.savefig("task2_outputs/rating_distribution.png")
plt.close()

# Graph 3: Price Outliers
plt.figure(figsize=(8, 5))
sns.boxplot(x=df["Price (£)"])
plt.title("Book Price Outlier Detection")
plt.xlabel("Price (£)")
plt.tight_layout()
plt.savefig("task2_outputs/price_outliers.png")
plt.close()

# Graph 4: Availability
plt.figure(figsize=(8, 5))
sns.countplot(data=df, x="Availability")
plt.title("Book Availability")
plt.xlabel("Availability")
plt.ylabel("Number of Books")
plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig("task2_outputs/book_availability.png")
plt.close()

# Graph 5: Price vs Rating
plt.figure(figsize=(8, 5))
sns.scatterplot(
    data=df,
    x="Rating",
    y="Price (£)"
)
plt.title("Relationship Between Book Price and Rating")
plt.xlabel("Rating")
plt.ylabel("Price (£)")
plt.tight_layout()
plt.savefig("task2_outputs/price_vs_rating.png")
plt.close()

# STEP 8: Save Cleaned Dataset
df.to_csv(
    "task2_outputs/cleaned_books_data.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\n" + "=" * 50)
print("EDA PROJECT COMPLETED SUCCESSFULLY!")
print("=" * 50)

print("\nAll graphs saved in task2_outputs folder.")
print("Cleaned dataset saved successfully.")
