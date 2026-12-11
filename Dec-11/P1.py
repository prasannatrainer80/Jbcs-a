from abc import ABC, abstractmethod
class Training(ABC):
    @abstractmethod
    def name(self):
        pass
    @abstractmethod
    def email(self):
        pass

class Pavan(Training):
    def name(self):
        return "Name is Pavan..."

    def email(self):
        return "Email is pavan@gmail.com"

class Harshini(Training):
    def name(self):
        return "Name is Harshini..."
    def email(self):
        return "Email is harshini@gmail.com"

class Somesh(Training):
    def email(self):
        return "Email is someshish.com"

    def name(self):
        return "Name is Somesh..."

obj1=Pavan()
print(obj1.name())
print(obj1.email())

obj2=Harshini()
print(obj2.name())
print(obj2.email())

obj3=Somesh()
print(obj3.name())
print(obj3.email())