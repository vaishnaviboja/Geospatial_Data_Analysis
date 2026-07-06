import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Read Dataset
df = pd.read_csv("sales_data.csv")

# Step 2: Display Dataset
print("\n===== SALES DATA =====")
print(df)

# Step 3: Dataset Information
print("\n===== DATASET INFO =====")
print(df.info())

# Step 4: Missing Values
print("\n===== MISSING VALUES =====")
print(df.isnull().sum())

# Step 5: Remove Duplicate Rows
df = df.drop_duplicates()

# Step 6: Summary Statistics
print("\n===== SUMMARY =====")
print(df.describe())

# Step 7: Total Sales
print("\nTotal Sales =", df["Sales"].sum())

# Step 8: Highest Sales City
highest = df.loc[df["Sales"].idxmax()]
print("\nHighest Sales City")
print(highest)

# Step 9: High Demand but Low Store Presence
print("\n===== HIGH DEMAND - LOW STORES =====")
result = df[(df["Sales"] > 1500) & (df["Stores"] < 5)]
print(result)

# Step 10: Scatter Plot
plt.figure(figsize=(8,6))
plt.scatter(df["Longitude"], df["Latitude"], s=df["Sales"]/5)

for i in range(len(df)):
    plt.text(df["Longitude"][i], df["Latitude"][i], df["City"][i])

plt.title("Geospatial Sales Analysis")
plt.xlabel("Longitude")
plt.ylabel("Latitude")
plt.grid(True)

plt.show()