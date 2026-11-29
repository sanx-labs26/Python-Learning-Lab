# Finally Block

try:
    number = int(input("Enter a number:"))
    print("Number:",number)

except ValueError:
    print("Invaild input")

finally:
    print("Program execution completed")
