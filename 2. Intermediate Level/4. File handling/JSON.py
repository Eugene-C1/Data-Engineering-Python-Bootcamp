import json

# writing to a JSON file
employee_data = [
    {
        "employee_id": 101,
        "name": "Alice",
        "department": "Engineering",
        "projects": ["Project X", "Project Y"]
    },
    {
        "employee_id": 102,
        "name": "Bob",
        "department": "Sales",
        "projects": ["Project A", "Project B"]
    }
]

with open('datasets/employees.json', 'w') as json_file:
    json.dump(employee_data, json_file, indent=4)

# Reading a JSON file
with open('datasets/employees.json', 'r') as json_file:
    data = json.load(json_file)
    print('Content of employees.json:\n', data)