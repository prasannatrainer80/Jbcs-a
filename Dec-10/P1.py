from abc import ABC, abstractmethod
class Training(ABC):
    @abstractmethod
    def name(self):
        pass
    @abstractmethod
    def email(self):
        pass

class Karan(Training):
    def name(self):
        return "Karan"
    def email(self):
        return "karan@gmail.com"

class Bhavana(Training):
    def name(self):
        return "Bhavana"
    def email(self):
        return "bhavana@gmail.com"

class Tarun(Training):
    def name(self):
        return "Tarun"
    def email(self):
        return "tharun@gmail.com"

obj1=Karan()
obj2=Bhavana()
obj3=Tarun()

print("Name is  ", obj1.name())
print("Email is  ", obj1.email())

print("Name is  ", obj2.name())
print("Email is  ", obj2.email())

print("Name is  ", obj3.name())
print("Email is  ", obj3.email())
