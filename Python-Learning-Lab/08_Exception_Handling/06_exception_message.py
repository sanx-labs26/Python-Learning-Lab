# Exception Message

try:
    number = int(input("Enter a Number:"))
    result = 10/number

except Exception as error:
    print("Error Occurred:",error)