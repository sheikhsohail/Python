"""Topic 4: Operators"""

a, b = 10, 3

# Arithmetic
print(a + b, a - b, a * b)
print(a / b)    # division: 3.333...
print(a // b)   # whole-number division: 3
print(a % b)    # remainder: 1
print(a ** b)   # power: 1000

# Comparison (result is True or False)
print(a > b, a < b, a == b, a != b)

# Logical
print(a > 5 and b > 5)   # False
print(a > 5 or b > 5)    # True
print(not a > 5)         # False

# Assignment shortcuts
total = 0
total += 5
total *= 2
print(total)             # 10

# PRACTICE
# 1. Calculate the area and perimeter of a rectangle.
# 2. Check whether a number is even using %.
