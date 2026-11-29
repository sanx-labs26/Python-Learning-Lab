# Dictionary Reader

import csv
with open("students.csv","r") as file:
    reader = csv.DictReader(file)

    for student in reader:
        print("Name:",student["Name"])
        print("Age:",student["Age"])
        print("Course:",student["Course"])
        print()