a = {30, 40}
b = {30, 40, 50, 60}

print(a.issubset(b)) # returns true if all items in this set exist in the other
print(b.issuperset(a)) # returns true when it includes all itmes of the other set

# vip customer --- .issubset ---> master customer table
# vip customer <--- .issuperset --- master customer table

print(a.isdisjoint(b))  # returns true if both sets share no items 
                        # usually used when a table is split into two set
                        # and is used to check if there's no overlapping