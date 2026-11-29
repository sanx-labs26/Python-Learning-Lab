# Multiple Exception 

try:
    num1 = int(input("Enter a number:"))
    num2 = int(input("Enter a number:"))

    result = num1/num2

    print("Result:",result)

except ValueError:
    print("Please Enter only NUmbers")

except ZeroDivisionError:
    print("Second Number Cannot be Zero")

except Exception as error:
    print("Unexpected error:",error)