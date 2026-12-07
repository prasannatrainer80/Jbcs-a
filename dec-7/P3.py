class Person:
    def display_person(self):
        print("Person details")

class Employee(Person):
    def display_employee(self):
        print("Employee details")

obj = Employee()
obj.display_person()
obj.display_employee()