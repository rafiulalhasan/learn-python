# Defining Functions
def greet(name):
    """This function greets a person"""
    return f"Hello, {name}!"

message = greet("Alice")
print(message)  # Output: Hello, Alice!

# Function Parameters
# Default parameters
def power(base, exponent=2):
    return base ** exponent

print(power(3))      # Output: 9 (3^2)
print(power(3, 3))   # Output: 27 (3^3)

# Keyword arguments
def introduce(name, age, city):
    return f"{name} is {age} years old and lives in {city}"

print(introduce(age=25, city="New York", name="Alice"))
# Output: Alice is 25 years old and lives in New York

# Lambda Functions
# Anonymous functions
square = lambda x: x ** 2
print(square(5))  # Output: 25

# Common use: with map, filter
numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x**2, numbers))
print(squared)  # Output: [1, 4, 9, 16, 25]

evens = list(filter(lambda x: x % 2 == 0, numbers))
print(evens)  # Output: [2, 4]
