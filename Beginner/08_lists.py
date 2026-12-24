"""Topic 8: Lists (ordered and changeable)"""

fruits = ["apple", "banana", "mango"]
print(fruits[0], fruits[-1], len(fruits))

fruits.append("orange")        # add at the end
fruits.insert(1, "grapes")     # add at position 1
fruits.remove("banana")        # remove by value
last = fruits.pop()            # remove and return the last item
print(fruits, "removed:", last)

fruits[0] = "kiwi"             # change an item
fruits.sort()
print(fruits)

for index, fruit in enumerate(fruits, start=1):
    print(index, fruit)

# List comprehension: build a list in one line
squares = [n * n for n in range(1, 6)]
print(squares)
print(sum(squares), max(squares), min(squares))

# PRACTICE
# 1. Find the second largest number in a list.
# 2. Make a list of the even numbers from 1 to 20.
