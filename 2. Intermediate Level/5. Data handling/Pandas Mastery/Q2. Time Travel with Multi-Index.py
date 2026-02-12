# Question: Welcome to Time Travel with Multi-Index! 
# You are given a multi-index time series dataset of sales data 
# for different regions and product categories. Your task is 
# to perform advanced time series analysis and manipulation to 
# answer the following questions:

# 1. What is the total sales for each region and product category over time?
# 2. Calculate the moving average of sales for each region and product category.
# 3. Identify the region with the highest sales growth rate.
# 4. Determine the top-selling product category for each region.
# 5. Find the month with the highest overall sales.

import pandas as pd
import numpy as np

# Seed for reproducibility
np.random.seed(1)

# Generate date range
date_range = pd.date_range(start='2023-01-01', end='2023-12-31', freq='ME')

# Regions and product categories
regions = ['North Pole', 'South Pole', 'East Egg', 'Westworld']
product_categories = ['Gizmos', 'Widgets', 'Doodads', 'Thingamajigs']

# Generate synthetic sales data
data = []
for region in regions:
    for category in product_categories:
        sales = np.random.randint(1000, 5000, size=len(date_range))
        for date, sale in zip(date_range, sales):
            data.append([region, category, date, sale])

# Create DataFrame
sales_data = pd.DataFrame(data, columns=['Region', 'Product_Category', 'Date', 'Sales'])

# Set multi-index
sales_data.set_index(['Region', 'Product_Category', 'Date'], inplace=True)

# Display the dataset
print("Sales Data DataFrame:")
print(sales_data)

# 1. What is the total sales for each region and product category over time?
total_sales = sales_data.groupby(['Region', 'Product_Category']).resample('ME', level='Date').sum()
print('Total Sales per region and product category:\n', total_sales)

# 2. Calculate the moving average of sales for each region and product category.
moving_avg_sales = total_sales.groupby(['Region', 'Product_Category']).rolling(window=3).mean()
print("Step 2: Moving Average of Sales for Each Region and Product Category")
print(moving_avg_sales.reset_index(level=[0, 1]), "\n")

# 3. Identify the region with the highest sales growth rate.
sales_growth = total_sales.groupby(level='Region').sum().pct_change().fillna(0)
highest_growth_rate = sales_growth['Sales'].idxmax()
print(f'Highest Growth Region: {highest_growth_rate}\n')

# 4. Determine the top-selling product category for each region.
top_selling_product = total_sales.groupby(['Region', 'Product_Category']).sum().groupby(level='Region').idxmax()
print(f'Highest Selling Product Per Region: \n{top_selling_product}')

# 5. Find the month with the highest overall sales.
total_monthly_sales = total_sales.groupby(['Date']).sum()
highest_sales_month = total_monthly_sales['Sales'].idxmax()
print(f'\nHighest monthly sales: \n{highest_sales_month.strftime('%Y-%m')}')

