# Basics of NumPy Arrays

import numpy as np

# 1d array from a list
array_1d = np.array([1, 2, 3, 4, 5])
print('1d Array:', array_1d)

# 2d array from a list of lists
array_2d = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])
print('2d array:\n', array_2d)

# Array opperations
a = np.array([10, 20, 30])
b = np.array([1, 2, 3])

# element-wise addition
print('Addition:', a + b)

# Element-wise multiplication
print('Multiplication', a * b)

# Element-wise square root
print('Square root of "a":', np.sqrt(a))

# Indexing and Slicing

# 1d array
array_1d = np.array([10, 20, 30, 40, 50])

# accessing the first and last element
print('First Element:', array_1d[0])
print('Last Element:', array_1d[-1])

# Slicing to acess the first three elements
print('First three element:', array_1d[:3])

# Boolean indexing to find elements greater than 25
print('Elements greater than 25:', array_1d[array_1d > 25])

# Indexing and slicing examples
arr = [10, 20, 30, 40, 50]

# accessing elements
print(arr[0])
print(arr[-1])

# slicing
print(arr[0:3])
print(arr[2:])

# Pandas Indexing
import pandas as pd
df = pd.DataFrame({
    "A": [1, 2, 3], 
    "B": [4, 5, 6]
    })
print(df.iloc[0, 1])
print(df.iloc[0:2]) # rows, columns

# Linear Algebra operations

# Define two matrices
matrix_a = np.array([
    [1, 2], 
    [3, 4]
    ])
matrix_b = np.array([
    [5, 6], 
    [7, 8]
    ])

# Matrix Multiplcation
print('Matrix Product:\n', np.dot(matrix_a, matrix_b))

# Statisticl Functions

# Generating an array of sample data
sample_data = np.array([15, 25, 35, 45, 55, 65])

# Calculating mean, median, and standard deviation
print('Mean:', np.mean(sample_data))
print('Median:', np.median(sample_data))
print('Standard Deviation:', np.std(sample_data))
print('Variance:', np.var(sample_data))
print('Cumulative Sum:', np.cumsum(sample_data))