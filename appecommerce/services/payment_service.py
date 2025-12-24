# services/payment_service.py
from interfaces.payment_interface import PaymentInterface

class CashPayment(PaymentInterface):
    def pay(self, amount):
        print(f"Paid Rp{amount} with cash")

class EWalletPayment(PaymentInterface):
    def pay(self, amount):
        print(f"Paid Rp{amount} with e-wallet")
