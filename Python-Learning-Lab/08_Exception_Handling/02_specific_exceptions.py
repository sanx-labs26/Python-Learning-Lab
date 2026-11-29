# Specific Exceptions

try:
    number = int(input("Enter a number:"))
    result = 100/number

    print("Result:",result)

except ValueError:
    print("Please Enter Valid Integer Number")

except ZeroDivisionError:
    print("Cannot Divisiable by Zero")

