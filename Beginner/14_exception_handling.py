"""Topic 14: Exception handling (deal with errors without crashing)"""


def divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("Cannot divide by zero")
    except TypeError:
        print("Please use numbers only")
    else:
        print("Result:", result)        # runs if there was no error
    finally:
        print("Done")                   # always runs


divide(10, 2)
divide(10, 0)
divide(10, "a")

try:
    int("abc")
except ValueError as error:
    print("Error:", error)

try:
    open("missing.txt")
except FileNotFoundError:
    print("File not found")

# PRACTICE
# 1. Keep asking for a number until the user types a valid one.
# 2. Handle an IndexError when reading past the end of a list.
