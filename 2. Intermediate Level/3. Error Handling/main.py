# Error handling
try:
    with open('datasets/nonexistent_file.csv', 'r') as file:
        content = file.read()
except FileNotFoundError:
    print('File not found. Please check the file path.')
else:
    print('File read successfully')
finally:
    print('Execution Completed')