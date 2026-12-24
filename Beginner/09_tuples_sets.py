"""Topic 9: Tuples and sets"""

# Tuple: ordered, cannot be changed
point = (3, 4)
x, y = point                   # unpacking
print(point[0], x, y)

# Set: no duplicates, no fixed order
numbers = {1, 2, 2, 3, 3, 3}
print(numbers)                 # {1, 2, 3}
numbers.add(4)
numbers.discard(1)
print(numbers)

a = {1, 2, 3}
b = {3, 4, 5}
print(a | b)    # union
print(a & b)    # intersection
print(a - b)    # difference

# PRACTICE
# 1. Remove duplicates from [1, 1, 2, 5, 5].
# 2. Find the letters shared by "apple" and "grape".
