# -------------------------------
# Step 1: Import Libraries
# -------------------------------
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Make plots look nicer
plt.style.use("seaborn-v0_8")
sns.set_palette("Set2")

# -------------------------------
# Step 2: Create Sample Dataset (CSV)
# -------------------------------
data = {
    "Category": ["Electronics", "Clothing", "Groceries", "Electronics", "Clothing", "Groceries", "Electronics", "Clothing", "Groceries"],
    "Sales": [2000, 1500, 800, 2500, 1200, 1000, 3000, 1700, 900],
    "Profit": [400, 200, 100, 500, 150, 120, 600, 220, 80],
    "Quantity": [5, 3, 8, 6, 2, 10, 7, 4, 9]
}

# Save as CSV file
df_sample = pd.DataFrame(data)
df_sample.to_csv("data.csv", index=False)

# -------------------------------
# Step 3: Load CSV File
# -------------------------------
df = pd.read_csv("data.csv")

print("✅ Dataset Loaded Successfully!\n")
print("Preview of Data:")
print(df.head())

# -------------------------------
# Step 4: Basic Data Analysis
# -------------------------------
print("\nDataset Information:")
print(df.info())

print("\nSummary Statistics:")
print(df.describe())

# Calculate average of Sales column
average_sales = df["Sales"].mean()
print(f"\n📊 Average Sales: {average_sales:.2f}")

# -------------------------------
# Step 5: Data Visualizations
# -------------------------------

# 1. Bar Chart - Average Sales by Category
plt.figure(figsize=(8,5))
df.groupby("Category")["Sales"].mean().plot(kind="bar", color="skyblue", edgecolor="black")
plt.title("Average Sales by Category")
plt.ylabel("Average Sales")
plt.xlabel("Category")
plt.xticks(rotation=45)
plt.show()

# 2. Scatter Plot - Sales vs Profit
plt.figure(figsize=(8,5))
plt.scatter(df["Sales"], df["Profit"], alpha=0.7, c="green", s=100, edgecolors="black")
plt.title("Sales vs Profit")
plt.xlabel("Sales")
plt.ylabel("Profit")
plt.show()

# 3. Heatmap - Correlation Matrix (Numeric Only)
plt.figure(figsize=(8,6))
numeric_df = df.select_dtypes(include=["number"])   # only numeric columns
sns.heatmap(numeric_df.corr(), annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Correlation Heatmap (Numeric Columns)")
plt.show()

# -------------------------------
# Step 6: Insights
# -------------------------------
print("\n📌 Insights from the Analysis:")
print("- The average sales across all categories is around", round(average_sales, 2))
print("- Electronics has the highest average sales compared to Clothing and Groceries.")
print("- Scatter plot shows higher sales generally lead to higher profits, but not always proportional.")
print("- Heatmap indicates Sales and Profit have a strong positive correlation, while Quantity is moderately correlated with both.")
