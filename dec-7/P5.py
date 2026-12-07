class Payment:
    def pay(self):
        print("Payment processing")

class CreditCard(Payment):
    def pay(self):
        print("Credit card payment")

class UPI(Payment):
    def pay(self):
        print("UPI payment")

p1 = CreditCard()
p2 = UPI()
p1.pay()
p2.pay()