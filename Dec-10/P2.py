from abc import ABC, abstractmethod
class Animal(ABC):
    @abstractmethod
    def name(self):
        pass
    @abstractmethod
    def type(self):
        pass

class Lion(Animal):
    def name(self):
        return "Name is Lion"
    def type(self):
        return "Its Wild Animal"

class Crocodile(Animal):
    def name(self):
        return "Name is Crocodile"
    def type(self):
        return "Its Water Animal"

class Cow(Animal):
    def name(self):
        return "Name is Cow"
    def type(self):
        return "Mammals Category"

obj1=Lion()
obj2=Crocodile()
obj3=Cow()

print(obj1.name())
print(obj1.type())

print(obj2.name())
print(obj2.type())

print(obj3.name())
print(obj3.type())
