# Dictionary

# Creating a dictionary
student = {
    "name":"SanX",
    "age":19,
    "course":"Data Science & Data Analytics"
}
print("Original Dictionary:",student)

# Accessing Elements
print("Name:",student["name"])
print("Age:",student["age"])
print("Course:",student["course"])

# Adding Elements
student["attendance"] = 85
print("After Adding:",student)

# Updating Elements
student["age"] = 19
print("After Updating:",student)

# Removing Elements
student.pop("attendance")
print("After Removing:",student)

# Dictionary Methods
print("Keys:",student.keys())
print("values:",student.values())
print("items:",student.items())

# Looping Through Dictionary
for key, value in student.items():
    print(key,":",value)

# Nested Elements
students = {
    "student1":{"name":"Arun","mark":74},
    "student2":{"name":"Kumar","mark":86}
}

print("Nested Dictionary:",students)
print("First student:",students["student1"]["name"])