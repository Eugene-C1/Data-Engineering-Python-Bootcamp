users = {
    'id'    : 1,
    'age'   : 30,
    'city'  : 'berlin'
}

# Access
#rint(user['name']) # can break the code when key DNE
print(users.get('name', 'Unknown'))  # method to get value when key DNE, will not break code
                                    # safest way

# Checks
print('age' in users)
print('name' not in users)

# View Objects
print(users.keys())
print(users.values())
print(users.items()) # displays the key value together

# looping
for u in users:
    print(u, users[u])

for key, value in users.items():    # cleaner way to read and code
    print(key, value)

# Add, remove, update
users['name'] = 'John'  # Add

users['age'] = 25 # update
users.update({'age':40, 'city': 'paris'}) # update multiple value
print(users)

age = users.pop('salary', 'Not found') # not safe since it can break code
print(users)
print("Removed Items:", age)

users.popitem() # removes the last pair
print(users)

# Creation
user = {'id': None,
        'name': None,
        'age': None,
        'city': None 
        }

user = dict.fromkeys(['id', 'name', 'age', 'city'], None) # when creating a dictionary that have the same value
print(user)

user['age'] = 40
print(user)