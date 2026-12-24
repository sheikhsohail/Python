"""Topic 25: JSON and CSV files"""

import csv
import json

students = [{"name": "Ana", "score": 88}, {"name": "Bo", "score": 95}]

# JSON: good for nested data
with open("students.json", "w", encoding="utf-8") as file:
    json.dump(students, file, indent=2)

with open("students.json", encoding="utf-8") as file:
    print(json.load(file))

# CSV: good for tables, opens in Excel
with open("students.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["name", "score"])
    writer.writeheader()
    writer.writerows(students)

with open("students.csv", newline="", encoding="utf-8") as file:
    for row in csv.DictReader(file):
        print(row["name"], int(row["score"]))    # CSV values are text

# PRACTICE
# 1. Add a third student and save both files again.
# 2. Find the highest score in the CSV file.
