# Setting up API requests in Python

import os
import requests
import json
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# retrieve the API key from environement variables
api_key = os.getenv('WEATHER_API_KEY')

# Making API requests: Get Requests
api_url = 'http://api.weatherapi.com/v1/current.json'
params = {
    'key': api_key,
    'q': 'London',      # City to get the weather for
    'aqi': 'no'         # Air quality Index (optional)
}

# Making the GET request
response = requests.get(api_url, params=params)

# Checking response status
if response.status_code == 200:
    print('Data retrieved successfully!')
    data = response.json()
    pretty_json_sting = json.dumps(data, indent=4)
    print(pretty_json_sting)
else:
    print(f'Failed to retrieve data. Status code: {response.status_code}')

# Handling API Responses and Errors
try:
    # Making the GET requests with a timeout
    response = requests.get(api_url, params=params, timeout=5)
    response.raise_for_status() # raises an error for unsuccessful status code
    data = response.json()
    pretty_json = json.dumps(data, indent=4)
    print('Data Retrieved:', pretty_json)
except requests.exceptions.Timeout:
    print('Request timed out. Try again later.')
except requests.exceptions.RequestException as e:
    print('An error occurred:', e)


# Saving API data for further processing
import pandas as pd

# Assuming we received dat afrom the API
weather_data = {
    'city': ['London'],
    'temperature_celsius': [data['current']['temp_c']],
    'humidity': [data['current']['humidity']],
    'condition': [data['current']['condition']['text']]
}

# Create a dataframe
df_weather = pd.DataFrame(weather_data)

# Save to CSV
df_weather.to_csv('datasets/weather_data.csv', index=False)
print('Data saved to weather_data.csv')

# practical use case: building an API data pipeline
def fetch_weather_data(city, api_key):
    """Extract weather data for a specific city using WeatherAPI"""
    api_url = 'http://api.weatherapi.com/v1/current.json'
    params = {
        'key': api_key,
        'q': city,
        'aqi': 'no'
    }
    response = requests.get(api_url, params=params)
    if response.status_code == 200:
        return response.json()
    else:
        return None

def transform_weather_data(data):
    """Transform weather data by selecting relevant fields."""
    if data:
        transformed_data = {
            'city': data['location']['name'],
            'temperature_celcius': data['current']['temp_c'],
            'humidity': data['current']['humidity'],
            'condition': data['current']['condition']['text']
        }
        return transformed_data
    else:
        return None
    
def load_data_to_csv(data, filename='datasets/weather_data_pipeline.csv'):
    """Load Transformed data into a CSV file"""
    if data:
        df = pd.DataFrame([data]) # convert to dataframe
        df.to_csv(filename, mode='a', header=not pd.io.common.file_exists(filename), index=False)
        print(f'Data loaded successfully into {filename}')
    else:
        print('No data to load.')

# Example usage of the ETL pipeline
api_key = api_key
city = 'New Jersey'

# Extract
raw_data = fetch_weather_data(city, api_key)

# Transform
transformed_data = transform_weather_data(raw_data)

# Load
load_data_to_csv(transformed_data)