# tuple is a ordered collection that can't be changed
# after creation

my_tuple = (10, 30, 20, 10)

print(my_tuple) # ordered # allows duplicates
print(my_tuple[1]) # indexed

# my_tuple[1] = 100 #immutable
#print(my_tuple) 

print(sorted(my_tuple)) # this is a list but not a tuple
