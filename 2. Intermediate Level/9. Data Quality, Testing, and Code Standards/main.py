# Data validation techniques and quality checks

import pandas as pd
import os
import kagglehub
path = kagglehub.dataset_download("brendan45774/test-file")

# Load the titanic dataset
data = pd.read_csv(os.path.join(path, 'tested.csv'))

# Check for missing values
missing_data = data.isnull().sum()
print('Missing values in each column:\n', missing_data)

# Validate column data types
print('\nData Types:\n', data.dtypes)

# Validate unique values in categorical columns
print('"\nUnique values in "Sex" column:', data['Sex'].unique())

# Writing Unit Tests for data pipelines using python's unittest framework

import unittest
import pandas as pd

# Define the transform_data function directly in this script
def transform_data(data):
    """
    Transforms the data by handling missing values, removing duplicates,
    and standardizing data formats.

    Parameters:
    data (DataFrame): The raw data to be transformed.

    Returns:
    DataFrame: Transformed data.
    """
    # Handling missing values
    data.loc[:, 'Age'] = data['Age'].fillna(data['Age'].mean())
    data.loc[:, 'Fare'] = data['Fare'].fillna(data['Fare'].median())

    # Remove unnecessary column
    #data = data.drop('Cabin', axis=1)

    # Removing duplicates
    data = data.drop_duplicates()

    # standardizing text format
    data['Name'] = data['Name'].str.title()
    data['Sex'] = data['Sex'].str.lower()

    # adding a new derived column: Age group
    data['Age_Group'] = pd.cut(data['Age'], bins=[0, 12, 18, 50, 100], labels=['Child', 'Teen', 'Adult', 'Senior'])

    print('Data Transformed Successfully')
    return data

# Define the unit test for the transform_data function
class TestTransformData(unittest.TestCase):
    def setUp(self):
        """
        Set up a sample dataset with missing values and duplicates for testing
        """

        self.data = pd.DataFrame({
            "PassengerId": [1, 2, 3, 3, 5],
            "Survived": [0, 1, 1, 1, 0],
            "Pclass": [3, 1, 3, 3, 3],
            "Name": ["John Doe", "Jane Smith", "Alice Brown", "Alice Brown", "Linda Lee"],
            "Sex": ["male", "female", "female", "female", "female"],
            "Age": [22, 38, None, None, 28],
            "Fare": [7.25, 71.2833, 7.925, 7.925, None]
        })

    
    def test_transform_data(self):
        """
        Test the transform_data functoin for expected transformations.
        """
        transformed_data = transform_data(self.data.copy())

        # Chck missing values are filled
        self.assertFalse(transformed_data['Age'].isnull().any(), 'Age column has missing values')
        self.assertFalse(transformed_data['Fare'].isnull().any(), 'Fare column has missing values')

        # Check for duplicates
        self.assertEqual(len(transformed_data), len(transformed_data.drop_duplicates()), 'Duplicates not removed')

        # Check that 'Age_Group' column was created
        self.assertIn('Age_Group', transformed_data.columns, 'Age_Group column not created')

        # Check standardized formatting for text
        self.assertTrue(transformed_data['Name'].str.istitle().all(), 'Names are not properly capitalized')
        self.assertTrue(transformed_data['Sex'].str.islower().all(), 'Sex column is not in lowercase')

if __name__ == '__main__':
    unittest.main(argv=[''], exit=False)