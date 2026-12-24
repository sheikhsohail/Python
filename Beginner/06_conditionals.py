"""Topic 6: if, elif, else"""

marks = 72

if marks >= 90:
    print("Grade A")
elif marks >= 70:
    print("Grade B")
elif marks >= 50:
    print("Grade C")
else:
    print("Fail")

# Nested condition
age = 20
has_ticket = True

if age >= 18:
    if has_ticket:
        print("You may enter")
    else:
        print("Please buy a ticket")
else:
    print("Adults only")

# One-line form
status = "adult" if age >= 18 else "minor"
print(status)

# PRACTICE
# 1. Check whether a number is positive, negative or zero.
# 2. Find the largest of three numbers.
