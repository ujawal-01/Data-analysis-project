import pandas as pd
import matplotlib.pyplot as plt

# Load CSV file
df = pd.read_csv("sales_data.csv")

# Show first 5 rows
print("\nFIRST 5 ROWS:\n")
print(df.head())

# Dataset info
print("\nDATASET INFO:\n")
print(df.info())

# Summary statistics
print("\nSUMMARY STATISTICS:\n")
print(df.describe())

# Filter data
high_sales = df[df["Sales"] > 500]

print("\nHIGH SALES:\n")
print(high_sales)

# Group by Region
region_sales = df.groupby("Region")["Sales"].sum()

print("\nTOTAL SALES BY REGION:\n")
print(region_sales)

# Best region insight
best_region = region_sales.idxmax()

print(f"\nBest sales region is: {best_region}")

# Graph
region_sales.plot(kind="bar")

plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Sales")

plt.show()