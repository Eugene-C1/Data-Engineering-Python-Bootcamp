# Question: Welcome to Pivot Table Puzzles! You are given a 
# dataset of whimsical workshops attended by various mythical 
# creatures. Each creature attends multiple workshops, and you 
# need to analyze their attendance and performance. Your task is
#  to use pivot tables to answer the following questions:

# 1. Create a pivot table showing the total hours attended by each creature for each workshop.
# 2. Calculate the average score of each creature for each workshop.
# 3. dentify the workshop with the highest average score.
# 4. Determine the total number of workshops attended by each creature.
# 5. Find the creature with the highest total score across all workshops.

import pandas as pd
import numpy as np

# Seed for reproducibility
np.random.seed(404)

# Generate synthetic data
creature_ids = np.arange(1, 21)
creature_names = ['Unicorn Ulysses', 'Phoenix Phoebe', 'Dragon Draco', 'Goblin Greta', 'Elf Elrond']
workshops = ['Wand Making', 'Spell Weaving', 'Potion Brewing', 'Crystal Gazing', 'Herbology']
hours_options = np.arange(1, 11)
score_options = np.arange(50, 101)

data = []
for creature in creature_ids:
    creature_name = np.random.choice(creature_names)
    num_workshops = np.random.randint(1, len(workshops) + 1)
    attended_workshops = np.random.choice(workshops, num_workshops, replace=False)
    for workshop in attended_workshops:
        hours_attended = np.random.choice(hours_options)
        score = np.random.choice(score_options)
        data.append([creature, creature_name, workshop, hours_attended, score])

# Create DataFrame
workshop_attendance = pd.DataFrame(data, columns=['creature_id', 'creature_name', 'workshop_name', 'hours_attended', 'score'])

# Display the dataset
print("Workshop Attendance DataFrame:")
print(workshop_attendance.head())

# 1. Create a pivot table showing the total hours attended by each creature for each workshop.
