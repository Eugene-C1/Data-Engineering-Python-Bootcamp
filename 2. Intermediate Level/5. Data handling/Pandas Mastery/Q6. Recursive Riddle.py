# Question: Welcome to the Recursive Riddle! You are given 
# a dataset containing information about a series of magical 
# quests and the hierarchical structure of tasks within each 
# quest. Each task may depend on the completion of other tasks. 
# Your task is to use recursive techniques to answer the 
# following questions:

# 1. Determine the total number of tasks in each quest.
# 2. Identify the task that has the most dependencies in each quest.
# 3. Calculate the total time required to complete each quest.
# 4. Find the deepest level of task dependency in each quest.
# 5. List the tasks in each quest in the order they should be completed.

import pandas as pd
import numpy as np
import copy

# Seed for reproducibility
np.random.seed(202)

# Generate synthetic data
quest_ids = np.arange(1, 6)
task_ids = np.arange(1, 21)
task_names = ['Gather Ingredients', 'Cast Spell', 'Brew Potion', 'Enchant Object', 'Defeat Monster', 'Rescue Ally', 'Find Hidden Path', 'Solve Puzzle', 'Forge Weapon', 'Tame Beast']
depends_on_options = [None] + list(task_ids)

data = []
for quest in quest_ids:
    num_tasks = np.random.randint(5, 10)
    tasks = np.random.choice(task_ids, num_tasks, replace=False)
    for task in tasks:
        depends_on = np.random.choice(depends_on_options, np.random.randint(0, 3)).tolist() if np.random.rand() > 0.3 else None
        time_required = np.random.randint(1, 5) * 10  # Time required in minutes
        data.append([quest, task, np.random.choice(task_names), depends_on, time_required])

# Create DataFrame
magical_quests = pd.DataFrame(data, columns=['quest_id', 'task_id', 'task_name', 'depends_on', 'time_required'])

# Convert lists of single elements to integers and empty lists to None
magical_quests['depends_on'] = magical_quests['depends_on'].apply(lambda x: x if isinstance(x, list) and x else None)

# Display the dataset
print("Magical Quests DataFrame:")
print(magical_quests.head())

# 1. Determine the total number of tasks in each quest.
number_of_quest = magical_quests.groupby('quest_id')['task_id'].value_counts().reset_index()
total_quest = number_of_quest.groupby('quest_id')['count'].sum().reset_index()
total_quest.columns = ['quest_id', 'total_tasks']
print('Q1. Total number of tasks in each quest: ')
print(total_quest)

# 2. Identify the task that has the most dependencies in each quest.
number_task = copy.deepcopy(magical_quests)

number_task['num_dependencies'] = number_task['depends_on'].apply(
    lambda x: len(x) if isinstance(x, list) else 0
)

most_dependencies = number_task.nlargest(10, 'num_dependencies')
print('Q2. Task with the most dependencies:\n', most_dependencies[['quest_id', 'task_id', 'num_dependencies']])

# 3. Calculate the total time required to complete each quest.
total_time_required = magical_quests.groupby('quest_id')['time_required'].sum().reset_index()

print(total_time_required)

# 4. Find the deepest level of task dependency in each quest.
# Make a copy
magical_quests_copy = copy.deepcopy(magical_quests)

# Build safe dependency dictionary
dependencies_dict = {
    row['task_id']: [
        dep for dep in row['depends_on']
        if dep is not None and dep in magical_quests_copy['task_id'].values
    ]
    if isinstance(row['depends_on'], list) else []
    for _, row in magical_quests_copy.iterrows()
}

def get_depth(task_id, visited=None):
    if visited is None:
        visited = set()
    
    # If we see the same task again, we found a cycle
    if task_id in visited:
        return 1  # stop the chain here
    
    visited.add(task_id)
    
    deps = dependencies_dict.get(task_id, [])
    
    # Base case
    if not deps:
        return 1
    
    # Recursive case
    return 1 + max(get_depth(dep, visited.copy()) for dep in deps)


# Apply
magical_quests_copy['dependency_level'] = magical_quests_copy['task_id'].apply(get_depth)
deepest_depth = magical_quests_copy.loc[magical_quests_copy.groupby(['quest_id'])['dependency_level'].idxmax()]
print(deepest_depth[['quest_id', 'dependency_level']])

# 5. List the tasks in each quest in the order they should be completed.
