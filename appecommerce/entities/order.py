# entities/order.py
class Order:
    def __init__(self, id, user_id, total, order_date):
        self.id = id
        self.user_id = user_id
        self.total = total
        self.order_date = order_date
