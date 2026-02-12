import pandas as pd

# Writing to a Parquet file
user_data = pd.DataFrame({
    'user_id': range(1,6),
    'age': [23, 35, 45, 30, 27],
    'purchase_amount': [100.5, 200.75, 300.1, 150.0, 250.5]
})
user_data.to_parquet('datasets/user_purchases.parquet', index=False)

# reading from a parquet file
df_user = pd.read_parquet('datasets/user_purchases.parquet')
print('Content of user_purchases.partquet:\n', df_user)