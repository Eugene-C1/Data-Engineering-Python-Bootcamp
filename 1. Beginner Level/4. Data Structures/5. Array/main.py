import numpy as np

my_array = np.array([1, 2, 3, 4, 5])
array2 = np.array([6, 7, 8, 9, 10])
#my_array = np.array([1, 2, 3, 4, 5], dtype=np.float64) # floating point

#print the last element
print(my_array[-1])

#set the value at index 2 to 10
#my_array[2] = 10
print(my_array)

# add the array element-wise
result = my_array + array2
print(result)
# result (7 9 18 13 15)

# find min and max
print(np.min(my_array))
print(np.max(my_array))

# sort array asc
print(np.sort(my_array))

# sort array desc
print(np.flip(my_array))

# calculate the mean
print(np.mean(my_array))

# calculate the median
print(np.median(my_array))

# calculate the standard deviation
print(np.std(my_array))

# multiply matrices
matrix1 = np.array([
    [1.1, 2.2, 3.3],
    [4.4, 5.5, 6.6]
    ])

matrix2 = np.array([
    [7.7, 8.8],
    [9.9, 10.10],
    [11.11, 12.12]
])

print(np.dot(matrix1, matrix2))


# transpose a matrix (swap column and rows)
matrix = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

print(np.transpose(matrix))