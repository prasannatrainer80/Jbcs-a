class Person:
    def person_details(self):
        print("Person class")
        
class Employee(Person):
    def employee_details(self):
        print("Employee class")

class Developer(Employee):
    def developer_details(self):
        print("Developer class")

obj = Developer()
obj.person_details()
obj.employee_details()
obj.developer_details()