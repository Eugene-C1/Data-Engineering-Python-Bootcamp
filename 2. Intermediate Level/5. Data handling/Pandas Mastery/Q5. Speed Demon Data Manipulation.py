# Question: Welcome to Speed Demon Data Manipulation! 
# You are given a dataset of various fantastical creatures 
# and their race times in different races. The data is enormous, 
# and you need to optimize your data manipulation techniques to 
# answer the following questions:

# 1. Calculate the average race time for each creature.
# 2. Identify the top 3 fastest creatures based on their average race time.
# 3. Determine the race with the highest average race time.
# 4. Find the creature with the most race wins (i.e., shortest time in each race).
# 5. Calculate the total number of races each creature has participated in.

import pandas as pd
import numpy as np

# Seed for reproducibility
np.random.seed(101)

# Generate synthetic data
race_ids = np.arange(1, 101)
creature_names = ['Speedy Snail', 'Dashy Dragon', 'Rapid Rabbit', 'Fleet-Footed Fairy', 'Quick Quokka', 'Swift Sphinx', 'Nimble Niffler', 'Brisk Banshee']

data = []
for race in race_ids:
    for creature in creature_names:
        race_time = np.random.uniform(10, 120)  # Race times in seconds
        data.append([race, creature, race_time])

# Create DataFrame
race_times = pd.DataFrame(data, columns=['race_id', 'creature_name', 'race_time'])

# Display the dataset
print("Race Times DataFrame:")
print(race_times.head())

# 1. Calculate the average race time for each creature.
avg_race_times_creature = race_times.groupby('creature_name')['race_time'].mean().reset_index()
print('Q1. Average race time:')
print(avg_race_times_creature)

# 2. Identify the top 3 fastest creatures based on their average race time.
fastest_avg_creature = avg_race_times_creature.nsmallest(3, 'race_time')
print('Q2. Top 3 Fastest Avg Time:')
print(fastest_avg_creature)

# 3. Determine the race with the highest average race time.
avg_race_times = race_times.groupby(['race_id'])['race_time'].mean().reset_index()
fastest_avg_race = avg_race_times.loc[[avg_race_times['race_time'].idxmax()]]
print('Q3. Race with highest average time:')
print(fastest_avg_race)

# 4. Find the creature with the most race wins (i.e., shortest time in each race).
round_winners = race_times.loc[race_times.groupby(['race_id'])['race_time'].idxmax()]
most_wins = round_winners['creature_name'].value_counts().idxmax()
print('Q4. Creature with the most wins:', most_wins)

# 5. Calculate the total number of races each creature has participated in.
creature_race_frequency = race_times.groupby(['creature_name'])['race_id'].value_counts().reset_index()
total_race_creatures = creature_race_frequency.groupby('creature_name')['count'].sum()
print(total_race_creatures)
