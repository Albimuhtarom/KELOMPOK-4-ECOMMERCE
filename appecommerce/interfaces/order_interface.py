from abc import ABC, abstractmethod

class OrderRepositoryInterface(ABC):

    @abstractmethod
    def create_order(self, user_id, total, order_date):
        pass

    @abstractmethod
    def add_order_item(self, order_id, product_id, quantity, price):
        pass

    @abstractmethod
    def update_product_stock(self, product_id, new_stock):
        pass
