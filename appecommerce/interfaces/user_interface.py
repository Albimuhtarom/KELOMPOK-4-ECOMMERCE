from abc import ABC, abstractmethod

class UserRepositoryInterface(ABC):

    @abstractmethod
    def add(self, user):
        pass

    @abstractmethod
    def get_by_email(self, email):
        pass
