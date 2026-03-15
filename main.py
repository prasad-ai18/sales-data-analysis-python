"""
Project: Sales Data Analysis Dashboard
Author: B. Lakshmi Vara Prasad
Description: Analyze business sales data using Python
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


# Sample dataset
data = {
    "Order_ID": [101,102,103,104,105,106,107,108],
    "Product": ["Laptop","Phone","Laptop","Tablet","Phone","Laptop","Tablet","Phone"],
    "Region": ["South","North","East","West","South","East","North","West"],
    "Units_Sold": [5,10,3,6,8,4,7,9],
    "Price": [60000,20000,60000,30000,20000,60000,30000,20000],
    "Month": ["Jan","Jan","Feb","Feb","Mar","Mar","Apr","Apr"]
}

df = pd.DataFrame(data)

print("\n===== Sales Dataset =====\n")
print(df)


# Calculate revenue
df["Revenue"] = df["Units_Sold"] * df["Price"]

print("\n===== Dataset with Revenue =====\n")
print(df)


# Total revenue
total_revenue = df["Revenue"].sum()

print("\nTotal Revenue:", total_revenue)


# Best selling product
product_sales = df.groupby("Product")["Units_Sold"].sum()

print("\nUnits Sold by Product:\n", product_sales)

best_product = product_sales.idxmax()

print("\nBest Selling Product:", best_product)


# Sales by region
region_sales = df.groupby("Region")["Revenue"].sum()

print("\nRevenue by Region:\n", region_sales)


# Monthly revenue trend
monthly_sales = df.groupby("Month")["Revenue"].sum()

print("\nMonthly Revenue:\n", monthly_sales)


# Visualization 1: Product sales
plt.figure()
product_sales.plot(kind="bar")

plt.title("Units Sold by Product")
plt.xlabel("Product")
plt.ylabel("Units Sold")

plt.show()


# Visualization 2: Region revenue
plt.figure()
region_sales.plot(kind="pie", autopct="%1.1f%%")

plt.title("Revenue Distribution by Region")

plt.show()


# Visualization 3: Monthly revenue
plt.figure()
monthly_sales.plot(marker="o")

plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")

plt.show()
