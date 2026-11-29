# Raise Exceptions

age = int(input("Enter Your Age:"))

if age<0:
    raise ValueError("Age Cannot be Negative")

print("Age:",age)