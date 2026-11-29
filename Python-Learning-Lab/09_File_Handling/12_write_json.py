# Write Json

import json

student = {
    "Name": "SanX",
    "Age": 19,
    "Course": "Data Science & Data Analytics"
}

with open("student.json","w") as file:
    json.dump(student,file,indent=4)

print("JSON File Created")