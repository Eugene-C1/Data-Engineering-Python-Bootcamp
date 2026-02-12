a = {10, 20, 30, 40}

a.add(5)
print(a)

#a.update({1, 2})

a |= {1, 2} # shortcut for a.update()

# a.remove(100) # not safe since it can break the code when value doesn't exist

a.discard(100) # discards value but doesn't break if value doesn't exist.
print(a)

