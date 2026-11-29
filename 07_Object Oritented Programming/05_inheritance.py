# Inheritance 

class person:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def display_person(self):
        print("Name:",self.name)
        print("Age:",self.age)

class Student(person):
    def __init__(self, name, age,course):
        super().__init__(name, age)
        self.course = course

    def display_person(self):
        super().display_person()
        print("Course:",self.course)

Student1 = Student("SanX",19,"Data Science & Data Analytics")

Student1.display_person()