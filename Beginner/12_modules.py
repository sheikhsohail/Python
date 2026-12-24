"""Topic 12: Modules (ready-made code you can import)"""

import math
import random
from datetime import date

print(math.sqrt(16))        # 4.0
print(math.pi)
print(math.ceil(4.2), math.floor(4.8))

print(random.randint(1, 6))                      # dice roll
print(random.choice(["red", "green", "blue"]))

today = date.today()
print(today)
print(today.year, today.month, today.day)

# PRACTICE
# 1. Calculate the area of a circle using math.pi.
# 2. Make a number guessing game with random.randint.
