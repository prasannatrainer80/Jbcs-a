class Employ:
    def name(self):
        print("Gen Value")
    def email(self):
        print("Gen Email")
    def age(self):
        print("Gen Age")

class Tejas(Employ):
    def name(self):
        print("Name is Tejaswi")
    def email(self):
        print("Email is Tejaswi@gmail.com")
    def age(self):
        print("Age is 20")

obj = Tejas()
obj.name()
obj.email()
obj.age()