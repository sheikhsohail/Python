"""Topic 3: Input and output"""

# input() waits for the user to type. It always returns text (str).
name = input("What is your name? ")
age = int(input("How old are you? "))      # type a whole number

# f-strings put variables inside text.
print(f"Hello, {name}!")
print(f"Next year you will be {age + 1}.")

# Formatting numbers
price = 49.5
print(f"Price: {price:.2f}")               # Price: 49.50

# PRACTICE
# 1. Ask for two numbers and print their sum.
# 2. Ask for a favourite food and print a sentence about it.
