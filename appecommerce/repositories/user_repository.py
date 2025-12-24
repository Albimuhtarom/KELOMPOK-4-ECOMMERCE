from database.database import get_connection
from entities.user import User
from interfaces.user_interface import UserRepositoryInterface

class UserRepository(UserRepositoryInterface):

    def __init__(self):
        self.conn = get_connection()

    def add(self, user):
        cursor = self.conn.cursor()
        cursor.execute(
            "INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
            (user.name, user.email, user.password)
        )
        self.conn.commit()
        user.id = cursor.lastrowid
        return user

    def get_by_email(self, email):
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM users WHERE email=?", (email,))
        row = cursor.fetchone()
        if row:
            return User(row["id"], row["name"], row["email"], row["password"])
        return None
