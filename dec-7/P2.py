class Employee:
    company = "Infosys"
    def __init__(self, name):
        self.name = name    # Instance method

    def display(self):
        print(self.name)

    # Class method
    @classmethod
    def change_company(cls, company):
        cls.company = company

    # Static method
    @staticmethod
    def calculate_bonus(salary):
        return salary * 0.10

e1 = Employee("Ravi")
e1.display()
Employee.change_company("Wipro")
print(Employee.company)
print(Employee.calculate_bonus(50000))