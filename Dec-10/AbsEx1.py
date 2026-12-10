from abc import ABC, abstractmethod
class Training(ABC):
    @abstractmethod
    def name(self):
        pass
    @abstractmethod
    def email(self):
        pass

class Pallavi(Training):
    def name(self):
        return "Name is Palllavi..."

    def email(self):
        return "Email is pallavi@gmail.com"

class Varsha(Training):
    def name(self):
        return "Name is Varsha..."

    def email(self):
        return "Email is Varsha@gmail.com"

obj1=Pallavi()
print(obj1.name())
print(obj1.email())

obj2=Varsha()
print(obj2.name())
print(obj2.email())