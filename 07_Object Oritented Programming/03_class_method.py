# Class Methods

class Student:
    def __init__(self,name,age,course):
        self.name = name
        self.age = age
        self.course = course

    def display_details(self):
        print("Student Name:",self.name)
        print("Student Age:",self.age)
        print("Student Course:",self.course)

    def study(self):
        print(self.name,"is study python programming language")
        print(self.course, "he studied in HICAS")

student1 = Student("SanX",19,"Data Science & Data Analytics")

student1.display_details()
student1.study()