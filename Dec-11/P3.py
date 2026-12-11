from abc import ABC, abstractmethod

class Payment(ABC):

    @abstractmethod
    def payment(self, amount):
        pass


class GooglePay(Payment):

    def payment(self, amount):
        print("Google Pay Payment:", amount)


class CreditCard(Payment):

    def payment(self, amount):
        print("Credit Card Payment:", amount)


class PayPal(Payment):

    def payment(self, amount):
        print("PayPal Payment:", amount)


# Polymorphism
def make_payment(obj, amount):
    obj.payment(amount)


g = GooglePay()
c = CreditCard()
p = PayPal()

make_payment(g, 5000)
make_payment(c, 3000)
make_payment(p, 2000)