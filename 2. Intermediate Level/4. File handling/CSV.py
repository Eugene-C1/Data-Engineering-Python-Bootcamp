# CSV file (.csv)

import pandas as pd

# writing a dataframe to a CSV file
product_data = pd.DataFrame({
    'Product': ['Widget A', 'Widget B', 'Widget C'],
    'Price': [10.99, 14.99, 7.99],
    'Stock': [50, 20, 100]
})
product_data.to_csv('datasets/product_data.csv', index=False)

# reading from a CSV file
df = pd.read_csv('datasets/product_data.csv')
print('Content of product_data.csv\n', df)
