"""Topic 7: Loops"""

# for loop with range(start, stop). stop is not included.
for i in range(1, 6):
    print(i)

# Loop over text
for letter in "Hi":
    print(letter)

# while loop repeats as long as the condition is True
count = 3
while count > 0:
    print("Countdown:", count)
    count -= 1

# continue skips one round, break stops the loop
for i in range(1, 10):
    if i == 3:
        continue
    if i == 6:
        break
    print(i)            # 1 2 4 5

# PRACTICE
# 1. Print the multiplication table of 7.
# 2. Add all numbers from 1 to 100.
