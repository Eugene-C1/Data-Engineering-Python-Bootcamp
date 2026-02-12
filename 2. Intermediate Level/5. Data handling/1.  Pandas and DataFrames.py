# Introduction to Pandas and DataFrames

import pandas as pd
import os
import kagglehub

path = kagglehub.dataset_download("ashishkumarjayswal/titanic-datasets")

# Loading the Titanic dataset
csv_path = os.path.join(path, 'titanic.csv')
df_titanic = pd.read_csv(csv_path)
print("First few rows of Titanic dataset:\n", df_titanic.head())

# Data cleaning and preprocessing techniques

# Checking for missing values in Titanic dataset
print('Missing values:\n', df_titanic.isnull().sum())

# Filling missing values in the 'Age' column with the column's median
df_titanic['Age'] = df_titanic['Age'].fillna(df_titanic['Age'].median())

# Dropping rows with any missing value in critical columns
df_titanic = df_titanic.dropna(subset=['Fare', 'Cabin'])

# Checking for missing values in Titanic dataset
print('Data after handling missing values:\n', df_titanic.isnull().sum())

# Removing duplicate rows
df_titanic = df_titanic.drop_duplicates()
print('Data after removing duplicates:\n', df_titanic.shape)

# Data manipulation and Aggregation
# Filtering passengers with fare above 50
high_fare_passengers = df_titanic[df_titanic['Fare'] > 50]
print('Passengers with higher than 50 Fare:\n', high_fare_passengers.head())

# Sorting data by 'Age' in descending order
df_titanic_sorted = df_titanic.sort_values(by=['Age'], ascending=False)
print('Passengers sorted in descending order:\n', df_titanic_sorted.head())

# Grouping by 'Pclass' and calculating average 'Fare' and 'Age'
grouped_data = high_fare_passengers.groupby('Pclass')[['Age', 'Fare']].mean().reset_index()
print('Average Fare and Age by Passenger Class:\n', grouped_data)

# Basic Data visualizatoin for quick insights
import matplotlib.pyplot as plt

# Plotting a histogram of the 'Age' column
df_titanic['Age'].plot(kind='hist', bins=10, title='Age Distribution')
plt.xlabel('Age')
# plt.show()

# bar plot of average fare by passenger class
grouped_data.plot(kind='bar', x='Pclass', y='Fare', title='Average Fare by Passenger Class')
plt.xlabel('Passenger Class')
plt.ylabel('Average Fare')
plt.show()
