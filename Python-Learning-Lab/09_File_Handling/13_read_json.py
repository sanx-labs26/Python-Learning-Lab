# Read JSON

import json

with open("student.json","r") as file:
    student = json.load(file)

print("Name:",student["Name"])
print("Age:",student["Age"])
print("Course:",student["Course"])
