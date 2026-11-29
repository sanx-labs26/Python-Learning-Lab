# Employee Based Problem

class Employee:
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary

    def display_details(self):
        print("Name:",self.name)
        print("Salary:",self.salary)


    def annual_details(self):
        return self.salary*12


employee1 = Employee("SanX",250000)

employee1.display_details()
print("Annual Salary:",employee1.annual_details())