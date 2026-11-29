# Try Except Else

try:
    number = int(input("Enter a number:"))
    result = number*2

except ValueError:
    print("Invaild input")

else:
    print("Result:",result)