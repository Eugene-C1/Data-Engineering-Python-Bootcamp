# filter(function, iterable)

letters = ['a', 'b', 'c', '', None, False]

print(list(filter(None, letters))) # None removes None, False, Empty values
print(list(filter(bool, letters))) # bool removes None, False, Empty values, only true values n > 0

items = ['sql', '123', 'python', '42']
print(list(filter(str.isalpha, items)))

for i in filter(str.isalpha, items):
    print(i)

