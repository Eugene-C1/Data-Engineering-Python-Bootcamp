a = {10, 20, 30, 40}
b = {30, 40, 50, 60}

# Mathematical Operations
print(a.union(b))   # all unique values from both sets, removes duplicates
                    # does not change orignal sets

print(a | b)        # shortcut for a.union


# intersection
print(a.intersection(b))    # return values that exist in both sets.
print (a & b)               # shortchut for a.intersection


# difference
print(a.difference(b))      # return values in a but not in b
print(a - b)                # shortcut for a.difference


# symmetric_difference
print(a.symmetric_difference(b))    # return values that are not shared by both sets
print(a ^ b)                        # shortcut for symmetric_difference()