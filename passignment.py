
"""
Project: E-Commerce Sales Data Analysis
Author: Abdullah Khan

Description:
This project performs exploratory data analysis (EDA)
on an e-commerce sales dataset using Pandas and Matplotlib.

Key Analysis:
- Data inspection and cleaning
- Revenue and sales calculations
- Category-wise sales analysis
- Product performance analysis
- City and regional sales analysis
- Customer and payment method analysis
- Monthly sales analysis
- Data visualization
"""

# ============================================================
# 1. Import Libraries
# ============================================================

import pandas as pd
import matplotlib.pyplot as plt


# ============================================================
# 2. Load Dataset
# ============================================================

DATA_PATH = "data/ecommerce_sales_analysis.csv"

data = pd.read_csv(DATA_PATH)

print("\n========== DATASET LOADED ==========")
print(data.head())


# ============================================================
# 3. Data Inspection
# ============================================================

print("\n========== FIRST 10 ROWS ==========")
print(data.head(10))

print("\n========== LAST 10 ROWS ==========")
print(data.tail(10))

print("\n========== DATASET INFORMATION ==========")
data.info()

print("\n========== DATASET SHAPE ==========")
print(data.shape)

print("\n========== MISSING VALUES ==========")
print(data.isnull().sum())

print("\n========== DUPLICATE ROWS ==========")
print(data.duplicated().sum())

print("\n========== DUPLICATE ORDER IDs ==========")
print(data['order_id'].duplicated().sum())

print("\n========== DATASET COLUMNS ==========")
print(data.columns)

print("\n========== STATISTICAL SUMMARY ==========")
print(data.describe())


# ============================================================
# 4. Data Preparation
# ============================================================

# Convert order_date into datetime format
data['order_date'] = pd.to_datetime(data['order_date'])

# Extract month and year
data['months'] = data['order_date'].dt.month
data['year'] = data['order_date'].dt.year


# ============================================================
# 5. Sales and Revenue Calculations
# ============================================================

# Calculate total sales before discount
data['Total_Sales'] = (
    data['unit_price'] * data['quantity']
)

# Calculate discount amount
data['discount_amount'] = (
    data['Total_Sales'] * data['discount_pct'] / 100
)

# Calculate final revenue after discount
data['Final_Revenue'] = (
    data['Total_Sales'] - data['discount_amount']
)

print("\n========== TOTAL SALES ==========")
print(data['Total_Sales'].sum())

print("\n========== TOTAL DISCOUNT ==========")
print(data['discount_amount'].sum())

print("\n========== FINAL REVENUE ==========")
print(data['Final_Revenue'].sum())


# ============================================================
# 6. Category-Wise Sales Analysis
# ============================================================

category_sales = (
    data.groupby('category')['Total_Sales']
    .sum()
    .sort_values(ascending=False)
)

print("\n========== CATEGORY-WISE SALES ==========")
print(category_sales)


# ============================================================
# 7. Product Performance Analysis
# ============================================================

product_quantity = (
    data.groupby('product')['quantity']
    .sum()
    .sort_values(ascending=False)
)

print("\n========== PRODUCTS BY QUANTITY SOLD ==========")
print(product_quantity)

top_products = (
    data.groupby('product')['Total_Sales']
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\n========== TOP 10 PRODUCTS BY SALES ==========")
print(top_products)


# ============================================================
# 8. City-Wise Sales Analysis
# ============================================================

city_sales = (
    data.groupby('city')['Total_Sales']
    .sum()
    .sort_values(ascending=False)
)

print("\n========== CITY-WISE SALES ==========")
print(city_sales)


# ============================================================
# 9. Payment Method Analysis
# ============================================================

payment_methods = data['payment_method'].value_counts()

print("\n========== PAYMENT METHOD USAGE ==========")
print(payment_methods)


# ============================================================
# 10. Customer Type Analysis
# ============================================================

customer_revenue = (
    data.groupby('customer_type')['Final_Revenue']
    .sum()
)

customer_percentage = (
    customer_revenue / customer_revenue.sum()
) * 100

print("\n========== CUSTOMER TYPE REVENUE ==========")
print(customer_revenue)

print("\n========== CUSTOMER REVENUE PERCENTAGE ==========")
print(customer_percentage)


# ============================================================
# 11. Monthly Sales Analysis
# ============================================================

monthly_sales = (
    data.groupby('months')['Total_Sales']
    .sum()
    .sort_index()
)

print("\n========== MONTHLY SALES ==========")
print(monthly_sales)


# ============================================================
# 12. Customer Rating Analysis
# ============================================================

average_rating = data['customer_rating'].mean()

print("\n========== AVERAGE CUSTOMER RATING ==========")
print(average_rating)


# ============================================================
# 13. Region-Wise Sales Analysis
# ============================================================

regional_sales = (
    data.groupby('region')['Total_Sales']
    .sum()
    .sort_values(ascending=False)
)

print("\n========== REGION-WISE SALES ==========")
print(regional_sales)


# ============================================================
# 14. Discount Analysis
# ============================================================

discount_sales = (
    data.groupby('discount_pct')['Total_Sales']
    .sum()
    .sort_values(ascending=False)
)

print("\n========== DISCOUNT-WISE SALES ==========")
print(discount_sales)


# ============================================================
# 15. Data Visualization
# ============================================================

# ----- Category-Wise Sales Bar Chart -----

category_sales.plot(
    kind='bar',
    color='orange',
    figsize=(10, 5)
)

plt.title('Category-Wise Sales')
plt.xlabel('Categories')
plt.ylabel('Total Sales')
plt.ticklabel_format(style='plain', axis='y')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('visualizations/category_sales.png')
plt.show()


# ----- Monthly Sales Line Chart -----

monthly_sales.plot(
    kind='line',
    linestyle='--',
    linewidth=2,
    marker='o',
    color='blue',
    figsize=(10, 5)
)

plt.title('Monthly Sales Trend')
plt.xlabel('Month')
plt.ylabel('Total Sales')
plt.grid(True)
plt.tight_layout()
plt.savefig('visualizations/monthly_sales.png')
plt.show()


# ----- Payment Method Pie Chart -----

payment_methods.plot(
    kind='pie',
    autopct='%1.1f%%',
    figsize=(7, 7)
)

plt.title('Payment Method Distribution')
plt.ylabel('')
plt.tight_layout()
plt.savefig('visualizations/payment_methods.png')
plt.show()


# ----- Top 10 Products Horizontal Bar Chart -----

top_products.sort_values().plot(
    kind='barh',
    color='red',
    figsize=(10, 6)
)

plt.title('Top 10 Products by Sales')
plt.xlabel('Total Sales')
plt.ylabel('Products')
plt.ticklabel_format(style='plain', axis='x')
plt.tight_layout()
plt.savefig('visualizations/top_products.png')
plt.show()


# ----- Customer Rating Histogram -----

data['customer_rating'].plot(
    kind='hist',
    bins=5,
    color='green',
    edgecolor='black',
    figsize=(8, 5)
)

plt.title('Customer Rating Distribution')
plt.xlabel('Customer Ratings')
plt.ylabel('Frequency')
plt.tight_layout()
plt.savefig('visualizations/customer_ratings.png')
plt.show()


# ----- Category-Wise Sales Boxplot -----

data.boxplot(
    column='Total_Sales',
    by='category',
    figsize=(10, 5)
)

plt.title('Sales Distribution by Category')
plt.suptitle('')
plt.xlabel('Category')
plt.ylabel('Total Sales')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('visualizations/category_boxplot.png')
plt.show()


# ----- Discount vs Sales Scatter Plot -----

data.plot(
    kind='scatter',
    x='discount_pct',
    y='Total_Sales',
    color='purple',
    figsize=(8, 5)
)

plt.title('Discount Percentage vs Total Sales')
plt.xlabel('Discount Percentage')
plt.ylabel('Total Sales')
plt.grid(True)
plt.tight_layout()
plt.savefig('visualizations/discount_vs_sales.png')
plt.show()


# ============================================================
# 16. Final Project Summary
# ============================================================

print("\n========== PROJECT SUMMARY ==========")

print("Total Sales:", data['Total_Sales'].sum())
print("Total Discount:", data['discount_amount'].sum())
print("Final Revenue:", data['Final_Revenue'].sum())
print("Average Customer Rating:", average_rating)

print("\nAnalysis Completed Successfully!")

print("\nAuthor: Abdullah Khan")
