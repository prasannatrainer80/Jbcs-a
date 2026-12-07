employees = [    ("Ravi", 50000),    ("Kiran", 30000),
                 ("Sita", 70000),    ("John", 40000)]
employees.sort(key=lambda emp: emp[1])
print(employees)