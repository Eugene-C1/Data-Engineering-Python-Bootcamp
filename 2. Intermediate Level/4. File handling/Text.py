# Text files (txt)
# Writing to text file
with open('datasets/same_text.txt', 'w') as file:
    file.write('Hello, Data Engineering1\n')
    file.write("Working with text files in Python.\n")

# Reading from a text file
with open('datasets/same_text.txt', 'r') as file:
    content = file.read()
    print('Content of the text file:\n', content)