# Types of Methods

class Student:
    college = "HICAS"

    def __init__(self,name,age):
        self.name = name
        self.age = age

    # Instance Method
    def display(self):
        print("Name:",self.name)
        print("Age:",self.age)

    # Class Method
    @classmethod
    def display_college(cls):
        print("College:",cls.college)

    # Static Method
    @staticmethod
    def welcome():
        print("Welcome to Python OOP")

Student1 = Student("SanX",19)

Student1.display()
Student.display_college()
Student.welcome()
