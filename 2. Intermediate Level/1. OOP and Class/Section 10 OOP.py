# Classes and Objects in Python
class Passengers:
    def __init__(self, passenger_id, name, age, pclass, survived):
        self.__passenger_id = passenger_id      # Private attribute
        self.name = name
        self.age = age
        self.pclass = pclass
        self.survived = survived
    
    def display_info(self):
        return f'Passenger {self.name}, Age: {self.age}, Class: {self.pclass}, Survived: {self.survived}'

    # Encapsulation
    def get_passenger_id(self):
        return self.__passenger_id

# Create instances of the Passenger CLass
passenger1 = Passengers(1, 'John Doe', 22, 3, False)
passenger2 = Passengers(2, 'Jane Smith', 38, 1, True)

print(passenger1.display_info())
print(passenger2.display_info())
    
# Accessing private attributes
print(passenger1.get_passenger_id())


# Inheritance
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
class Passenger(Person): # Passenger inherits from Person
    def __init__(self, name, age, pclass, survived):
        super().__init__(name, age)
        self.pclass = pclass
        self.survived = survived

passenger = Passenger('Jane Smith', 38, 1, True)
print(f'{passenger.name} - Age: {passenger.age} - Class: {passenger.pclass}')

# Polymorphism

class Person:
    def info(self):
        return 'This is a person'

class Passenger(Person):
    def info(self):
        return 'This is a passenger'

class CrewMember(Person):
    def info(self):
        return 'This is a crew member.'

people = [Passenger(), CrewMember()]
for person in people:
    print(person.info())

# Abstraction
from abc import ABC, abstractmethod

class DataLoader(ABC): # Abstract base class
    @abstractmethod
    def load_data(self):
        pass

class CSVLoader(DataLoader):
    def load_data(self):
        return 'Loading data from CSV'

class JSONLoader(DataLoader):
    def load_data(self):
        return 'Loading data from JSON'
    
loader = CSVLoader()
print(loader.load_data())

# Practical use cases in Data Engineering
class Extract:
    def get_data(self):
        #Simulate data extraction
        return {'name': 'John Doe', 'age': 30}

class Transform:
    def process_data(self, data):
        # simulate data transformation
        data['name'] = data['name'].upper()
        return data
    
class Load:
    def save_data(self, data):
        # Simulate loading data into storage
        print('Data Loaded:', data)

# Using the ETL components together
data_extractor = Extract()
data_transformer = Transform()
data_loader = Load()

data = data_extractor.get_data()
transformed_data = data_transformer.process_data(data)
data_loader.save_data(transformed_data)