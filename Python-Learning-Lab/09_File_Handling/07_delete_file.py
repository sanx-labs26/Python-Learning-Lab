# Delete File

import os

filename = "old_student.txt"

if os.path.exists(filename):
    os.remove(filename)
    print("File Deleted Successfully")
else:
    print("File Not Found")