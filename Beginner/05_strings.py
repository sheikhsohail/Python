"""Topic 5: Strings"""

text = "Python Programming"

# Indexing starts at 0. Negative numbers count from the end.
print(text[0])      # P
print(text[-1])     # g

# Slicing: text[start:end], end is not included
print(text[0:6])    # Python
print(text[7:])     # Programming
print(text[::-1])   # reversed

# Common methods
print(len(text))
print(text.upper())
print(text.lower())
print(text.replace("Python", "Java"))
print(text.split())              # ['Python', 'Programming']
print("  hello  ".strip())
print(text.count("m"))
print("Py" in text)              # True

# PRACTICE
# 1. Count the vowels in your name.
# 2. Check whether "level" reads the same backwards.
