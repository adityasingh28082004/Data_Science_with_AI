# One important learning: Abstraction defines what a child class must do,
#  while each child class decides how to do it.
from abc import ABC, abstractmethod

class payment(ABC):
    @abstractmethod
    def pay(self, amount):
        pass


class UPIPayment(payment):
    def pay(self, amount):
        print(f"Paid {amount} using UPI")


class cardpayment(payment):
    def pay(self, amount):
        print(f"Paid {amount} using card")
    


if __name__ == "__main__":
    payment1 = UPIPayment()
    payment2 = cardpayment()

    payments = [payment1, payment2]

    for payment in payments:
        payment.pay(2000)
    