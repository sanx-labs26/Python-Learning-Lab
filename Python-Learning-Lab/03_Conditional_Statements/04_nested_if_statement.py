# Nested If Statement
# A nested if statement is an if statement that is contained within another if statement. It allows you to check multiple conditions and execute different blocks of code based on those conditions.

attendance = 85
grade = "B"

if attendance >= 75:
    if grade == "A":
        print("Student is eligible for the exam and has an excellent grade.")
    else:
        print("Student is eligible for the exam.")
else:
    print("Student is not eligible for the exam.")

print("Eligibility check completed.")