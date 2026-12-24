"""Topic 22: Type hints and dataclasses"""

from dataclasses import dataclass, field


# Type hints describe expected types. Python does not enforce them.
def full_price(price: float, tax: float = 0.19) -> float:
    return round(price * (1 + tax), 2)


print(full_price(100))


# @dataclass writes __init__, __repr__ and == for you.
@dataclass
class Book:
    title: str
    pages: int
    tags: list[str] = field(default_factory=list)


first = Book("Python Basics", 200)
second = Book("Python Basics", 200)
first.tags.append("coding")

print(first)
print(second)
print(first == second)       # False, because the tags differ

# PRACTICE
# 1. Create a Student dataclass with a name and a list of marks.
# 2. Add a method with type hints that returns the average mark.
