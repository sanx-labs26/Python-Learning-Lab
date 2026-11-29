# Write Multiple Lines

students = [
    "SanX\n"
    "Arun\n"
    "Kumar\n"
    "Karthi\n"
]

with open("student.txt","w") as file:
    file.writelines(students)

print("Student Names Saved")

