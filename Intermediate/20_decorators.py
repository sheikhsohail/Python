"""Topic 20: Closures and decorators"""

from functools import wraps


# Closure: the inner function remembers values from the outer one.
def multiplier(factor):
    def multiply(x):
        return x * factor
    return multiply


double = multiplier(2)
print(double(8))


# Decorator: adds behaviour to a function without changing its code.
def log_call(func):
    @wraps(func)               # keeps the original function's name
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__} with {args}")
        result = func(*args, **kwargs)
        print(f"Result: {result}")
        return result
    return wrapper


@log_call
def add(a, b):
    return a + b


add(2, 3)

# PRACTICE
# 1. Write a decorator that measures how long a function takes.
# 2. Write a decorator that runs a function twice.
