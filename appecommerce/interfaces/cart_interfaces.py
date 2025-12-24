from abc import ABC, abstractmethod

class CartRepositoryInterface(ABC):

    @abstractmethod
    def add(self, user_id, product_id, quantity):
        pass

    @abstractmethod
    def get_by_user(self, user_id):
        pass

    @abstractmethod
    def clear(self, user_id):
        pass
