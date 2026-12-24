"""Topic 13: File handling"""

# "with" closes the file automatically.
# Modes: "w" write (replaces), "a" append, "r" read
with open("notes.txt", "w", encoding="utf-8") as file:
    file.write("First line\n")

with open("notes.txt", "a", encoding="utf-8") as file:
    file.write("Second line\n")

with open("notes.txt", "r", encoding="utf-8") as file:
    print(file.read())

# Read line by line
with open("notes.txt", encoding="utf-8") as file:
    for number, line in enumerate(file, start=1):
        print(number, line.strip())

# PRACTICE
# 1. Save five names to a file and read them back.
# 2. Count the words in notes.txt.
