# Write CSV 

import csv

students = [
    ["Name","Age","Course"],
    ["SanX",19,"Data Science & Data Analytics"],
    ["Arun",20,"Computer Science"],
    ["Kumar",18,"Statistics"],
    ["Karthi",22,"Artificial Intelligence"]
]

with open("students.csv","w",newline="") as file:
    writer = csv.writer(file)
    writer.writerows(students)

print("CSV File Created")
