# Question: Welcome to the GroupBy Gauntlet! You are given a dataset
#  of wacky wizard tournaments. Each tournament has multiple rounds, 
# and wizards earn points in each round. Your task is to perform 
# complex groupby operations to answer the following questions:

# 1. Calculate the total points for each wizard across all tournaments.
# 2. Identify the wizard with the highest average points per round.
# 3. Determine the tournament with the highest total points.
# 4. Find the wizard who won the most rounds (i.e., highest points in each round).
# 5. Calculate the average points per round for each tournament.
# 6. Determine the standard deviation of points for each wizard across all tournaments.
# 7. Identify the top 3 wizards with the most consistent performance (lowest standard deviation in points).
# 8. Calculate the cumulative points for each wizard across all tournaments over time.
# 9. Find the round in each tournament with the highest average points scored.
# 10. Determine the correlation between the number of rounds and total points scored for each wizard.

import pandas as pd
import numpy as np
import copy


# Seed for reproducibility
np.random.seed(42)

# Generate synthetic data
tournament_ids = np.arange(1, 6)
round_ids = np.arange(1, 11)
wizard_names = ['Merlin', 'Gandalf', 'Harry', 'Voldemort', 'Saruman', 'Dumbledore', 'Hermione', 'Ron']

data = []
for tournament in tournament_ids:
    for round_id in round_ids:
        for wizard in wizard_names:
            points = np.random.randint(0, 101)
            data.append([tournament, round_id, wizard, points])

# Create DataFrame
wizard_tournaments = pd.DataFrame(data, columns=['tournament_id', 'round_id', 'wizard_name', 'points'])

# Display the dataset
print("Wizard Tournaments DataFrame:")
print(wizard_tournaments.head())

# 1. Calculate the total points for each wizard across all tournaments.
total_points = wizard_tournaments.groupby(['wizard_name'])['points'].sum().reset_index()

print('1. Total Points for each wizard:\n', total_points)

# 2. Identify the wizard with the highest average points per round.
avg_point_per_round = wizard_tournaments.groupby('wizard_name')['points'].mean().reset_index()
avg_point_per_round_wizard = avg_point_per_round.loc[[avg_point_per_round['points'].idxmax()]]
print('2. Wizard with the highest average points per round:\n', avg_point_per_round_wizard)

# 3. Determine the tournament with the highest total points.
tournament_total_points = wizard_tournaments.groupby(['tournament_id'])['points'].sum().reset_index()
tournament_highest_points = tournament_total_points.loc[[tournament_total_points['points'].idxmax()]]
print('3. Tournament with the highest points: \n', tournament_highest_points)

# 4. Find the wizard who won the most rounds (i.e., highest points in each round).
round_winners = wizard_tournaments.loc[wizard_tournaments.groupby(['tournament_id', 'round_id'])['points'].idxmax()]
most_win_per_round = round_winners['wizard_name'].value_counts().idxmax()
print('4. Wizard with the most Round Wins:', most_win_per_round)

# 5. Calculate the average points per round for each tournament.
avg_point_tournament = wizard_tournaments.groupby(['tournament_id'])['points'].mean().reset_index()
print('5. Average Points per Round for Each Tournament:\n', avg_point_tournament)

# 6. Determine the standard deviation of points for each wizard across all tournaments.
std_deviation_tournament = wizard_tournaments.groupby(['wizard_name'])['points'].std().reset_index()
print('6. Standard deviation of points for each wizard:\n', std_deviation_tournament)

# Step 7: Identify the top 3 wizards with the most consistent performance (lowest standard deviation in points)
most_consistent_wizards = std_deviation_tournament.nsmallest(3, 'points')
print('7. Top 3 most consistent wizard:\n', most_consistent_wizards)

# Step 8: Calculate the cumulative points for each wizard across all tournaments over time
wizard_tournaments_sorted = wizard_tournaments.sort_values(by=['wizard_name', 'tournament_id', 'round_id'])
wizard_tournaments_sorted['cumulative_points'] = wizard_tournaments_sorted.groupby(['wizard_name'])['points'].cumsum()
print('8. Cumulative points for each wizard: \n', wizard_tournaments_sorted[['wizard_name', 'tournament_id', 'round_id', 'cumulative_points']])

# 9. Find the round in each tournament with the highest average points scored.
avg_points_round = wizard_tournaments.groupby(['tournament_id', 'round_id'])['points'].mean().reset_index()
highest_avg_points_tournament = avg_points_round.loc[avg_points_round.groupby('tournament_id')['points'].idxmax()]
print('9. Highest avg points each round per tournament:\n', highest_avg_points_tournament)

# 10. Determine the correlation between the number of rounds and total points scored for each wizard.
#wizard_corr = wizard_tournaments.groupby('wizard_name').apply(
#    lambda df: df['points'].corr(df['round_id'])
#)

total_score = wizard_tournaments.groupby(['wizard_name', 'tournament_id', 'round_id'])['points'].sum().reset_index()
wizard_corr = total_score.groupby('wizard_name').apply(
    lambda df: df['round_id'].corr(df['points'])
)
print('10. Correlation between number of round and points', wizard_corr)
