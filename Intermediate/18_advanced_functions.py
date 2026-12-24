"""Topic 18: Advanced functions"""


def total(*args):              # any number of values, received as a tuple
    return sum(args)


def profile(**kwargs):         # any number of named values, as a dictionary
    for key, value in kwargs.items():
        print(f"{key}: {value}")


print(total(1, 2, 3))
profile(name="Mia", city="Berlin")

# lambda: a small function without a name
square = lambda x: x * x
print(square(5))

numbers = [1, 2, 3, 4, 5]
print(list(map(lambda n: n * 10, numbers)))
print(list(filter(lambda n: n > 2, numbers)))

people = [("Ana", 31), ("Bo", 25), ("Cy", 28)]
print(sorted(people, key=lambda person: person[1]))   # sort by age

# PRACTICE
# 1. Write a function that returns the average of any number of values.
# 2. Sort a list of words by their length.
