# Name: Himesh Kumar Thakur
# Roll Number: RU-25-10592
# Unit: 5
# Question Number: 5.1

import pandas as pd
from pathlib import Path

BASE = Path(__file__).resolve().parent
data = [
    [1001, "2026-11-01", "North", "Electronics", "Mouse", 4, 500],
    [1002, "2026-11-02", "South", "Grocery", "Rice", 8, 60],
    [1003, "2026-11-03", "East", "Electronics", "Keyboard", 3, 900],
    [1004, "2026-11-04", "West", "Clothing", "Shirt", 5, 700],
    [1005, "2026-11-05", "North", "Grocery", "Tea", 6, 180],
    [1006, "2026-11-06", "South", "Electronics", "Headphones", 2, 1500],
    [1007, "2026-11-07", "East", "Clothing", "Jeans", 3, 1200],
    [1008, "2026-11-08", "West", "Grocery", "Oil", 4, 160],
    [1009, "2026-11-09", "North", "Electronics", "Webcam", 2, 1100],
    [1010, "2026-11-10", "South", "Clothing", "Jacket", 2, 1800],
    [1011, "2026-11-11", "East", "Grocery", "Flour", 10, 45],
    [1012, "2026-11-12", "West", "Electronics", "Speaker", 3, 1300],
    [1013, "2026-11-13", "North", "Clothing", "Shoes", None, 2200],
    [1014, "2026-11-14", "South", "Grocery", "Sugar", 7, None],
    [1015, "2026-11-15", "East", "Electronics", "Monitor", 1, 8500],
    [1016, "2026-11-16", "West", "Clothing", "Cap", 4, 300],
    [1016, "2026-11-16", "West", "Clothing", "Cap", 4, 300],
    [1003, "2026-11-03", "East", "Electronics", "Keyboard", 3, 900]
]
columns = ["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"]
df = pd.DataFrame(data, columns=columns)
print("Original rows:", len(df))
df = df.drop_duplicates().copy()
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

print("\\nCleaned DataFrame:")
print(df.to_string(index=False))
print("\\nRows selected using loc:")
print(df.loc[df["Total_Sales"] > 2000, ["Order_ID", "Product", "Total_Sales"]].to_string(index=False))
print("\\nFirst five rows using iloc:")
print(df.iloc[:5].to_string(index=False))
print("\\nRegion summary:")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]).round(2))
print("\\nCategory summary:")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]).round(2))
print("\\nDescriptive statistics:")
print(df["Total_Sales"].describe().round(2))
df.to_csv(BASE / "cleaned_sales.csv", index=False)
