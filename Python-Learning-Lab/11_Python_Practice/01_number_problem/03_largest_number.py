# largest Number Problem

a = int(input("Enter a Number:"))
b = int(input("Enter a Number:"))
c = int(input("Enter a Number:"))

if a >= b and a >= c:
    print("Largest:",a)
elif b >= a and b >= c:
    print("Largest:",b)
else:
    print("Largest:",c)