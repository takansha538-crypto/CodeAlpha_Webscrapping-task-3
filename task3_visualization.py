
# CodeAlpha Internship - Task 3
# Data Visualization using Python

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Set visualization style
sns.set_theme(style="whitegrid")

print("=" * 50)
print("       BOOK DATA VISUALIZATION PROJECT")
print("=" * 50)

# STEP 1: Load Dataset

df = pd.read_csv("books_data.csv", encoding="utf-8-sig")

df.columns = df.columns.str.strip()

print("\nDataset Loaded Successfully!")
print("Total Books:", len(df))

# STEP 2: Prepare Data

df["Price (£)"] = pd.to_numeric(
    df["Price (£)"], errors="coerce"
)

df["Rating"] = pd.to_numeric(
    df["Rating"], errors="coerce"
)

df = df.dropna(
    subset=["Price (£)", "Rating"]
).copy()

df["Availability"] = df["Availability"].fillna(
    "Unknown"
).astype(str).str.strip()

print("\nData Preparation Completed!")

# STEP 3: Create Output Folder

os.makedirs("task3_outputs", exist_ok=True)

# STEP 4: Create Dashboard

fig, axes = plt.subplots(2, 2, figsize=(15, 10))

fig.suptitle(
    "BOOK DATA VISUALIZATION DASHBOARD",
    fontsize=18,
    fontweight="bold"
)

# Chart 1: Book Price Distribution

sns.histplot(
    data=df,
    x="Price (£)",
    bins=20,
    kde=True,
    ax=axes[0, 0]
)

axes[0, 0].set_title("Book Price Distribution")
axes[0, 0].set_xlabel("Price (£)")
axes[0, 0].set_ylabel("Number of Books")

# Chart 2: Rating Distribution

sns.countplot(
    data=df,
    x="Rating",
    order=sorted(df["Rating"].unique()),
    ax=axes[0, 1]
)

axes[0, 1].set_title("Book Rating Distribution")
axes[0, 1].set_xlabel("Rating")
axes[0, 1].set_ylabel("Number of Books")

# Chart 3: Book Availability

availability_counts = df["Availability"].value_counts()

axes[1, 0].pie(
    availability_counts,
    labels=availability_counts.index,
    autopct="%1.1f%%",
    startangle=90
)

axes[1, 0].set_title("Book Availability")

# Chart 4: Price vs Rating

sns.scatterplot(
    data=df,
    x="Rating",
    y="Price (£)",
    ax=axes[1, 1]
)

axes[1, 1].set_title("Book Price vs Rating")
axes[1, 1].set_xlabel("Book Rating")
axes[1, 1].set_ylabel("Price (£)")

plt.tight_layout()

# Save Main Dashboard

plt.savefig(
    "task3_outputs/books_dashboard.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

# STEP 5: Top 10 Expensive Books

top_books = df.nlargest(10, "Price (£)")

plt.figure(figsize=(12, 7))

sns.barplot(
    data=top_books,
    x="Price (£)",
    y="Book Title"
)

plt.title("Top 10 Most Expensive Books")
plt.xlabel("Price (£)")
plt.ylabel("Book Title")

plt.tight_layout()

plt.savefig(
    "task3_outputs/top_10_expensive_books.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

# STEP 6: Display Important Insights

print("\n" + "=" * 50)
print("       DATA VISUALIZATION INSIGHTS")
print("=" * 50)

print("\nTotal Books Analyzed:", len(df))

print(
    "\nAverage Book Price:",
    round(df["Price (£)"].mean(), 2)
)

print(
    "\nMost Expensive Book:",
    df.loc[df["Price (£)"].idxmax(), "Book Title"]
)

print(
    "\nHighest Rating:",
    df["Rating"].max()
)

print("\nRating Counts:")
print(df["Rating"].value_counts().sort_index())

print("\nAvailability Counts:")
print(df["Availability"].value_counts())

print("\nTop 10 Expensive Books:")
print(top_books[["Book Title", "Price (£)"]].to_string(index=False))

print("\n" + "=" * 50)
print("DATA VISUALIZATION COMPLETED SUCCESSFULLY!")
print("=" * 50)

print("\nDashboard saved in task3_outputs folder.")
print("All visualization files are ready!")
