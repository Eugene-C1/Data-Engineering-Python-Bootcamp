# Question: Welcome to Regex Riddles in Data Cleaning! You are 
# given a dataset containing customer reviews for various 
# fantastical products. However, the data is quite messy with 
# inconsistent formats, typos, and random special characters. 
# Your task is to use regular expressions and other data cleaning 
# techniques to answer the following questions:

# Questions
# 1. Standardize the format of email addresses
# 2. Correct common typos in product names
# 3. Remove any special characters from the reviews
# 4. Extract and count the number of reviews mentioning the word "magic"
# 5. Identify the top 3 most frequently mentioned products in the reviews

import pandas as pd
import numpy as np
import re

# Seed for reproducibility
np.random.seed(24)

# Generate synthetic data
review_ids = np.arange(1, 21)
emails = ['user{}@example.com'.format(i) for i in range(1, 21)]
emails = [email.replace('user', 'UsEr-') if i % 2 == 0 else email for i, email in enumerate(emails)]
product_names = ['Magic Wand', 'Potion', 'Spell Book', 'Crystal Ball', 'Flying Broom']
typos = ['Magic Wnd', 'Potin', 'Spell Bok', 'Crystal Bll', 'Flyng Broom']

reviews = [
    "This {} is awesome! It's pure magic!".format(np.random.choice(product_names + typos))
    for _ in review_ids
]
special_characters = ['!', '@', '#', '$', '%', '^', '&', '*', '(', ')']
reviews = [
    review + ' ' + ''.join(np.random.choice(special_characters, 3))
    for review in reviews
]

# Create DataFrame
customer_reviews = pd.DataFrame({
    'review_id': review_ids,
    'email': emails,
    'product_name': [np.random.choice(product_names + typos) for _ in review_ids],
    'review_text': reviews
})

# Display the dataset
print("Customer Reviews DataFrame:")
print(customer_reviews)

# 1. Standardize the format of email addresses
customer_reviews['email'] = customer_reviews['email'].str.lower()
print('Q1. Standardized email address: ')
print(customer_reviews[['review_id', 'email']])

# 2. Correct common typos in product names
correct_dict = {
    'Spell Bok': 'Spell Book',
    'Potin': 'Potion',
    'Crystal Bll': 'Crystall Ball',
    'Magic Wnd': 'Magic Wand'
}

customer_reviews['product_name'] = customer_reviews['product_name'].replace(correct_dict)
customer_reviews['review_text'] = customer_reviews['review_text'].replace(correct_dict)
print('Q2. Correct common typos in product names:')
print(customer_reviews[['review_id', 'product_name']])


# 3. Remove any special characters from the reviews
customer_reviews['review_text'] = customer_reviews['review_text'].apply(
    lambda x: re.sub('[!,*)@#%(&$_?.^]', '', x)
)
print('Q3. Remove any special characters from the reviews')
print(customer_reviews[['review_id', 'review_text']])

# 4. Extract and count the number of reviews mentioning the word "magic"
magic_count_in_review = customer_reviews['review_text'].str.lower().str.count('magic').sum()
print('Q4. Number of Reviews mentioning "magic":', magic_count_in_review)

# 5. Identify the top 3 most frequently mentioned products in the reviews
product_mentions = customer_reviews['review_text'].str.extractall('({})'.format('|'.join(product_names)))
top_products = product_mentions[0].value_counts().head(3).reset_index()
top_products.columns = ['product', 'count']
print('Q5. Top Products most frequently mentioned in reviews: \n', top_products)

