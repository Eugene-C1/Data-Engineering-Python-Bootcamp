# combining two lists

letters = ['a', 'b', 'c']
numbers = [1, 2, 3]

print(list(zip(letters, numbers)))

for l, n in zip(letters, numbers):
    print(l, n)