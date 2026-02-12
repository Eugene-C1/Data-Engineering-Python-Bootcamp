import pandas as pd

# Writing to an Excel file
sales_data = pd.DataFrame({
    "Date": pd.date_range(start="2024-01-01", periods=5, freq="D"),
    "Product": ["Widget A", "Widget B", "Widget A", "Widget B", "Widget C"],
    "Sales": [200, 150, 300, 250, 100]
})
sales_data.to_excel("datasets/sales_data.xlsx", index=False)

#Reading from Excel file
df_sales = pd.read_excel('datasets/sales_data.xlsx')
print('Content of sales_data.xlsx', df_sales)
