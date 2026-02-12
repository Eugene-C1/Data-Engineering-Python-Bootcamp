# 1. Which customers ordered which products and at what price?
# 2. Calculate the total amount spent by each customer.
# 3. Identify the top 2 customers who spent the most.
# 4. Determine which products were never ordered.
# 5. Find the customer who ordered the highest quantity of a single product.

import pandas as pd
import numpy as np

# Seed for reproducibility
np.random.seed(0)

# Customers DataFrame
customers = pd.DataFrame({
    'customer_id': range(1, 11),
    'customer_name': ['Alice Apples', 'Bob Bananas', 'Charlie Cherries', 'David Dates', 'Eve Elderberries', 'Frank Figs', 'Grace Grapes', 'Hannah Honeydew', 'Ivy Iceberg', 'Jack Jicama']
})

# Products DataFrame
products = pd.DataFrame({
    'product_id': range(1, 11),
    'product_name': ['Widget Wonder', 'Gizmo Glitz', 'Doodad Delight', 'Thingamajig Thrill', 'Contraption Charm', 'Gadget Glow', 'Whatchamacallit Whimsy', 'Doohickey Dazzle', 'Whatsit Whiz', 'Gubbins Galore'],
    'product_price': np.random.uniform(10, 100, size=10).round(2)
})

# Orders DataFrame
orders = pd.DataFrame({
    'order_id': range(1, 21),
    'customer_id': np.random.choice(customers['customer_id'], size=20),
    'product_id': np.random.choice(products['product_id'], size=20),
    'order_quantity': np.random.randint(1, 10, size=20)
})

# Display the datasets
#print("Customers DataFrame:")
#print(customers, "\n")
#print("Products DataFrame:")
#print(products, "\n")
#print("Orders DataFrame:")
#print(orders)

# 1. Which customers ordered which products and at what price?

customer_order = customers.merge(orders, how='left', on='customer_id')
#print('Customer Order DataFrame:\n', customer_order.head())

customer_order_products = customer_order.merge(products, how='left', on='product_id')
print('Customer Order Products DataFrame:\n', customer_order_products.head())

sorted_customer_order_products = customer_order_products[['customer_name', 'product_name', 'order_quantity', 'product_price']]
print('Final Merged DataFrame:\n', sorted_customer_order_products.head())

# 2. Calculate the total amount spent by each customer.
sorted_customer_order_products = sorted_customer_order_products.assign(
    total_price = lambda x: x['order_quantity'] * x['product_price']
)
total_customer_spent = sorted_customer_order_products.groupby('customer_name')['total_price'].sum().reset_index()
print('Total Spent by customer:\n', total_customer_spent)

# 3. Identify the top 2 customers who spent the most.
top_2_spender = total_customer_spent.sort_values(by='total_price', ascending=False).head(2)
print('Top 2 Spender:\n', top_2_spender)

# 4. Determine which products were never ordered.
unique_orders = np.sort(orders['product_id'].unique())
unique_products = products[['product_id', 'product_name']]

no_order_products = unique_products[~unique_products['product_id'].isin(unique_orders)]
print('Product with no orders:\n', no_order_products)

# 5. Find the customer who ordered the highest quantity of a single product.

highest_customer_ordered = sorted_customer_order_products.sort_values(by='order_quantity', ascending=False).head(2)
print('Final Merged DataFrame:\n', highest_customer_ordered[['customer_name', 'product_name', 'order_quantity']])
