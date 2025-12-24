from entities.user import User
from interfaces.user_interface import UserRepositoryInterface

class UserService:
    def __init__(self, user_repository: UserRepositoryInterface):
        self.repo = user_repository

    def register(self, name, email, password):
        if self.repo.get_by_email(email):
            raise ValueError("Email sudah terdaftar")

        user = User(None, name, email, password)
        return self.repo.add(user)

    def login(self, email, password):
        user = self.repo.get_by_email(email)
        if not user or user.password != password:
            raise ValueError("Email atau password salah")
        return user
