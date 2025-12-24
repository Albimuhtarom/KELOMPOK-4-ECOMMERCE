from abc import ABC, abstractmethod

class ProductRepositoryInterface(ABC):

    @abstractmethod
    def add(self, product):
        pass

    @abstractmethod
    def get_all(self):
        pass

    @abstractmethod
    def get_by_id(self, product_id):
        pass

    @abstractmethod
    def update_stock(self, product_id, new_stock):
        pass
