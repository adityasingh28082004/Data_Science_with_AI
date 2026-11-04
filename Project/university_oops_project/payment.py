# One important learning: Abstraction defines what a child class must do,
#  while each child class decides how to do it.
from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay(self, student_name,amount):
        pass


class UPIPayment(Payment):
    def pay(self,student_name, amount):
     print(f"{student_name} paid {amount} using UPI")


class CardPayment(Payment):
    def pay(self,student_name, amount):
      print(f"{student_name} paid {amount} using Card")
    


if __name__ == "__main__":
    payment1 = UPIPayment()
    payment2 = CardPayment()

    payments = [payment1, payment2]

    for payment in payments:
        payment.pay('adi',2000)
    