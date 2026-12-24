"""Topic 11: Functions (reusable blocks of code)"""


def greet(name, message="Hello"):      # message has a default value
    print(f"{message}, {name}!")


def add(a, b):
    return a + b                       # send a result back


def min_max(values):
    return min(values), max(values)    # return two values


greet("Sara")
greet("Sara", "Good morning")
print(add(5, 7))

low, high = min_max([4, 9, 1])
print(low, high)

# Scope: a variable created inside a function stays inside it
x = 10


def change():
    x = 99
    print("inside:", x)


change()
print("outside:", x)                   # still 10

# PRACTICE
# 1. Write is_even(n) that returns True or False.
# 2. Write a function that converts Celsius to Fahrenheit.
