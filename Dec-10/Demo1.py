class Employ:
    def name(self):
        print("Gen Value")
    def email(self):
        print("Gen Email")
    def age(self):
        print("Gen Age")

class Raj(Employ):
    def name(self):
        print("Name is Raj")
    def email(self):
        print("Email is raj@gmail.com")
    def age(self):
        print("Age is 20")

class Bhavani(Employ):
    def name(self):
        print("Name is Bhavani")
    def email(self):
        print("Email is Bhavani@gmail.com")
    def age(self):
        print("Age is 20")

class Vidya(Employ):
    def name(self):
        print("Name is Vidya")
    def email(self):
        print("Email is Vidya@gmail.com")
    def age(self):
        print("Age is 20")

obj1=Vidya()
obj1.name()
obj1.email()
obj1.age()

obj2=Bhavani()
obj2.name()
obj2.email()
obj2.age()

obj3=Raj()
obj3.name()
obj3.email()
obj3.age()


