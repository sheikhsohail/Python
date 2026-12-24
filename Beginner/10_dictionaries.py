"""Topic 10: Dictionaries (key and value pairs)"""

student = {"name": "Ravi", "age": 22, "course": "Python"}

print(student["name"])
print(student.get("city", "Unknown"))   # default if the key is missing

student["city"] = "Berlin"              # add
student["age"] = 23                     # update
del student["course"]                   # delete

for key, value in student.items():
    print(f"{key}: {value}")

print(list(student.keys()))
print(list(student.values()))
print("name" in student)                # True

# PRACTICE
# 1. Store three friends and their phone numbers, then look one up.
# 2. Count how often each letter appears in "banana".
