from datetime import date

class Voucher:
    def __init__(self, code: str, discount_percent: float, expired_date: date, is_active=True):
        self.code = code
        self.discount_percent = discount_percent
        self.expired_date = expired_date
        self.is_active = is_active

    def is_valid(self) -> bool:
        return self.is_active and date.today() <= self.expired_date

    def calculate_discount(self, total: float) -> float:
        return total * (self.discount_percent / 100)
