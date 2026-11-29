# Check File

import os

filename = "student.txt"

if os.path.exists(filename):
    print("File Exists")
else:
    print("File Does Not Exist")