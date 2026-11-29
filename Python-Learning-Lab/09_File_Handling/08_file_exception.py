# File Exception

try:
    with open("student.txt","r") as file:
        content = file.read()
        print(content)

except FileNotFoundError:
    print("File Not Found")

except PermissionError:
    print("Permission Denied")
    