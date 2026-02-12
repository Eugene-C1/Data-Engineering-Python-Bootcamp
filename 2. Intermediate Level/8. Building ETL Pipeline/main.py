# Building a sample ETL pipeline in Python

import pandas as pd
import numpy as np
import os
import kagglehub
path = kagglehub.dataset_download("brendan45774/test-file")

# step 1 - extract
def extract_data(file_path):
    """
    Extracts data from a kaggle CSV file

    Parameters
    file_path (str): the path to the csv file

    Returns
    DataFrame: Loaded data as a Pandas Dataframe
    """

    try:
        data = pd.read_csv(file_path)
        print('Data Extracted Successfully')
        return data
    except Exception as e:
        print(f'Error in data extraction: {e}')
        return None
    
#file_path = os.path.join(path, 'tested.csv')
#data = extract_data(file_path)
#print(data.head())

# Step 2 - Transform
def transform_data(data):
    """
    Transform the data by handling missing values, removing duplicates,
    and standardizing data formats
    
    Parameters:
    data (DataFrame): The raw data to be transformed

    Returns:
    DataFrame: Transformed data
    """
    # Make an explicit copy of the DataFrame to avoid SettingWIthCopyWarning
    data = data.copy()

    # handling missing values
    data['Age'] = data['Age'].fillna(data['Age'].mean()) # fill missing value with mean()
    data['Fare'] = data['Fare'].fillna(data['Fare'].median())

    # remove duplicates
    data = data.drop_duplicates()

    # Standardizing text format
    data['Name'] = data['Name'].str.title() # capitalize names
    data['Sex'] = data['Sex'].str.lower() # convert gender to lowercase

    # Resetting PassengerId
    data = data.reset_index(drop=True)
    data['PassengerId'] = data.index + 1

    # Adding a new derived column: Age group
    data['Age_Group'] = pd.cut(data['Age'], bins=[0, 12, 18, 50, 100], labels=['Child', 'Teen', 'Adult', 'Senior'])

    print('Data Tranformed successfully.')
    return data

# transforming the extracted data
#transformed_data = transform_data(data)
#print(transformed_data.head())


# Step 3 - Load
def load_data(data, output_file):
    """
    Loads data into a CSV file

    # Parameters:
    data (DataFrame): The data to be saved
    output_file (str): The path where the file will be saved.
    """

    try:
        data.to_csv(output_file, index=False)
        print(f'Data loaded successfully to {output_file}')
    except Exception as e:
        print(f'Error in data loading: {e}')

# loading the transformed data to a new file
#output_file = 'datasets/titanic_transformed.csv'
#load_data(transformed_data, output_file)

# Putting it all together: Complete ETL Pipeline

def etl_pipeline(input_file, output_file):
    """
    Runs the ETL process: extracts, transforms, and loads the data

    Parameters:
    input_file (str): Path to the input CSV file
    output_file (str): path for saving the transformed data
    """

    # Extract data
    data = extract_data(input_file)

    # if extraction was successful, proceed with transformation and loading
    if data is not None:
        # Transform data
        transformed_data = transform_data(data)

        # Load data
        load_data(transformed_data, output_file)


# Running the ETL Pipeline
input_file = os.path.join(path, 'tested.csv')
output_file = 'datasets/titanic_transformed.csv'
etl_pipeline(input_file, output_file)