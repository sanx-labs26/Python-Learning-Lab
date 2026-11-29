# Factorial Number Problem

number = int(input("Enter a Number:"))

factorial = 1

if number <0:
    print("Factorial is nit defined for negative numbers")
else:
    for i in range(1,number+1):
        factorial *= i
    print("Factorial:",factorial)