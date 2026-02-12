# Parsing and Formatting Date Time data

from datetime import datetime

# Parsing a date-time string to a datetime object
date_str = '2024-11-12 17:54:27'
date_obj = datetime.strptime(date_str, '%Y-%m-%d %H:%M:%S')
print('Parsed datetime object:', date_obj)

# Formatting a datetime object to a string
formatted_date = date_obj.strftime('%B %d, %Y - %I:%M %p')
print('Formatted date string:', formatted_date)

# Common Date time operations
from datetime import timedelta

# Adding 5 days to the current date
current_date = datetime.now()
future_date = current_date + timedelta(days=5)
print('Current date:', current_date)
print('Future Date:', future_date)

# Extracting specific components
print('Year:', date_obj.year)
print('Month:', date_obj.month)
print('Day:', date_obj.day)
print('Hour:', date_obj.hour)
print('Minute:', date_obj.minute)
print('Second:', date_obj.second)

# handling date time data in ETL Pipelines
import pandas as pd
import os
# Load the weather data
import kagglehub

path = kagglehub.dataset_download("abdoashraf90/weather-data")
csv_path = os.path.join(path, 'data.csv')
df = pd.read_csv(csv_path)

# Parsing date-time columns if necessary
df['Formatted_Date'] = pd.to_datetime(df['Formatted_Date'])
print('DataFrame with parsed timestamps', df.head())

# Filtering data within a specific data range
start_date = '2006-01-01'
end_date = '2006-06-30'
filtered_df = df[(df['Formatted_Date'] >= start_date) & (df['Formatted_Date'] <= end_date)]
print('Filtered DataFrame:\n', filtered_df)

# Calculating time differences between rows
df['time_diff'] = df['Formatted_Date'].diff()
print('DataFrame with time differneces:\n', df)

