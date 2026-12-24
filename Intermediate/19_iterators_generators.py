"""Topic 19: Iterators and generators"""

# An iterator hands out one item at a time.
colors = iter(["red", "green"])
print(next(colors))
print(next(colors))
print(next(colors, "no more"))


# A generator uses yield. It pauses and resumes, which saves memory.
def countdown(n):
    while n > 0:
        yield n
        n -= 1


for value in countdown(3):
    print(value)

# Generator expression: like a list comprehension, with ()
print(sum(n * n for n in range(1_000_000)))

# PRACTICE
# 1. Write a generator for even numbers up to a limit.
# 2. Write a generator for the first n Fibonacci numbers.
