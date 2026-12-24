"""Topic 17: Comprehensions (build collections in one line)"""

numbers = [1, 2, 3, 4, 5, 6]

# List: [expression for item in items if condition]
print([n * n for n in numbers])
print([n for n in numbers if n % 2 == 0])
print(["even" if n % 2 == 0 else "odd" for n in numbers])

# Dictionary and set
print({n: n ** 3 for n in numbers})
print({len(word) for word in ["hi", "hello", "hey", "yo"]})

# Nested: flatten a 2D list
grid = [[1, 2], [3, 4], [5, 6]]
print([value for row in grid for value in row])

# PRACTICE
# 1. Make a list of the numbers from 1 to 50 that divide by 7.
# 2. Make a dictionary that maps each word in a sentence to its length.
