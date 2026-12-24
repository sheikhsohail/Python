"""Topic 2: Variables and data types"""

# A variable is a name that stores a value.
name = "Asha"          # str   (text)
age = 21               # int   (whole number)
height = 1.65          # float (decimal number)
is_student = True      # bool  (True or False)

print(name, age, height, is_student)
print(type(name), type(age), type(height), type(is_student))

# Type conversion
number_text = "50"
number = int(number_text)
print(number + 10)          # 60
print(str(age) + " years")  # 21 years
print(float(age))           # 21.0

# PRACTICE
# 1. Store a product name and price in variables and print them.
# 2. Convert "3.5" to a float and double it.
