import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
data = pd.read_csv("sales.csv")

# Show first rows
print(data.head())

# Total sales
total_sales = data["Sales"].sum()
print("Total Sales:", total_sales)

# Sales by category
category_sales = data.groupby("Category")["Sales"].sum()

print(category_sales)

# Create bar chart
category_sales.plot(kind="bar")

plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")

plt.show()