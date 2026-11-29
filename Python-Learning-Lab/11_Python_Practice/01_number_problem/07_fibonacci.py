# Fibonacci Series Problem

number = int(input("Enter a Number:"))

first = 0
second = 1

if number<=0:
    print("Enter a Positive Number")
else:
    for i in range(number):
        print(first, end=" ")

        next_number = first + second
        first = second
        second = next_number