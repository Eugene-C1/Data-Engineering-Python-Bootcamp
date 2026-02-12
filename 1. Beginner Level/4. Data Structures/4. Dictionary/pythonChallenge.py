user = {
    'id': 1,
    'name': 'John',
    'age': 30,
    'city': 'Berlin'
}

new_user = {}
# My code
#for key, value in user.items():
#   if isinstance(value, str):
#
#        new_user[key] = value.upper()

#for key, value in new_user.items():
#   print(key, value)

# video solution
new_user = {
    key: value.upper()
    for key, value in user.items()
    if isinstance(value, str)
}

print(new_user)


