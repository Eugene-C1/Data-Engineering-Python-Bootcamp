# Question: Welcome to the Statistician's Nightmare! You are given 
# a dataset of various magical creatures and their bizarre daily 
# activities. The data is filled with quirky statistics and 
# unusual measures. Your task is to perform statistical analysis 
# to answer the following questions:

# 1. Calculate the mean, median, and mode of the hours each creature spends on different activities.
# 2. Identify the creature with the highest variance in activity hours.
# 3. Determine the correlation between the number of magical spells cast and the hours spent on activities.
# 4. Find outliers in the dataset based on activity hours.
# 5. Perform a hypothesis test to determine if the average hours spent by creatures on "Flying" is different from "Potion Making."
import pandas as pd
import numpy as np
from scipy import stats

# Seed for reproducibility
np.random.seed(303)

# Generate synthetic data
creature_ids = np.arange(1, 21)
creature_names = ['Frodo Frog', 'Gimli Gnome', 'Luna Leprechaun', 'Percy Pixie', 'Trevor Troll']
activities = ['Flying', 'Potion Making', 'Spell Casting', 'Herb Gathering', 'Treasure Hunting']
hours_options = np.arange(0, 25)
spells_cast_options = np.arange(0, 101)

data = []
for creature in creature_ids:
    creature_name = np.random.choice(creature_names)
    for activity in activities:
        hours = np.random.choice(hours_options)
        spells_cast = np.random.choice(spells_cast_options)
        data.append([creature, creature_name, activity, hours, spells_cast])

# Create DataFrame
creature_activities = pd.DataFrame(data, columns=['creature_id', 'creature_name', 'activity', 'hours', 'spells_cast'])

# Display the dataset
print("Creature Activities DataFrame:")
print(creature_activities.head())


# 1. Calculate the mean, median, and mode of the hours each creature spends on different activities.
creature_act_mean = creature_activities.groupby(['creature_name', 'activity'])['hours'].mean().reset_index()
creature_act_median = creature_activities.groupby(['creature_name', 'activity'])['hours'].median().reset_index()
creature_act_mode = creature_activities.groupby(['creature_name', 'activity'])['hours'].agg(
    lambda x: x.mode().loc[0] if not x.mode().empty else None).reset_index()

print('Q1. Calculate the mean, median, and mode of the hours each creature spends on different activities:')
print('Mean:\n', creature_act_mean.head())
print('Media:\n', creature_act_median.head())
print('Mode:\n', creature_act_mode.head())

# 2. Identify the creature with the highest variance in activity hours.
creature_hours_variance = creature_activities.groupby(['creature_name'])['hours'].agg(
    lambda x: x.var()).reset_index()
highest_variance = creature_hours_variance.iloc[[creature_hours_variance['hours'].idxmax()]]

print('Q2. Creature with highest variance:\n', highest_variance)

# 3. Determine the correlation between the number of magical spells cast and the hours spent on activities.
corr_spell_cast_hour = creature_activities['spells_cast'].corr(creature_activities['hours'])

print('Q3. Correlatoin between the magical spells casts and hours spent on activities:', corr_spell_cast_hour)

# 4. Find outliers in the dataset based on activity hours.
Q1 = creature_activities['hours'].quantile(0.25)
Q3 = creature_activities['hours'].quantile(0.75)
IQR = Q3 - Q1

lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

outliers = creature_activities[(creature_activities['hours'] < lower_bound) | (creature_activities['hours'] > upper_bound)]
print('Q4. Outliers:\n', outliers)


# 5. Perform a hypothesis test to determine if the average hours spent by creatures on "Flying" is different from "Potion Making."
flying_hours = creature_activities[creature_activities['activity'] == 'Flying']['hours']
potion_hours = creature_activities[creature_activities['activity'] == 'Potion Making']['hours']

t_stat, p_value = stats.ttest_ind(flying_hours, potion_hours)
print('Q5. Hypothesis Test, average hours spent by creatures on "Flying" and "Potion Making"')
print('T-value:', t_stat)
print('P-Value:', p_value)

