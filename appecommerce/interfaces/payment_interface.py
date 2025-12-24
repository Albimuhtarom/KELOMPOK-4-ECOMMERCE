# interfaces/payment_interface.py
from abc import ABC, abstractmethod

class PaymentInterface(ABC):
    @abstractmethod
    def pay(self, amount):
        pass
