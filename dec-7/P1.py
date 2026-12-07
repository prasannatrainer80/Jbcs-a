class Employee:
    def __init__(self, empno, name, salary):
        self.empno = empno
        self.name = name
        self.salary = salary

    def __str__(self):
        return f'{self.empno}, {self.name}, {self.salary}'

obj1 = Employee(1, 'Rajesh', 67899)
print(obj1)