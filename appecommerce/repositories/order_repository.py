from database.database import get_connection
from interfaces.order_interface import OrderRepositoryInterface

class OrderRepositorySQLite(OrderRepositoryInterface):

    def __init__(self):
        self.conn = get_connection()

    def create_order(self, user_id, total, order_date):
        cursor = self.conn.cursor()
        cursor.execute(
            "INSERT INTO orders (user_id, total, order_date) VALUES (?, ?, ?)",
            (user_id, total, order_date)
        )
        return cursor.lastrowid

    def add_order_item(self, order_id, product_id, quantity, price):
        cursor = self.conn.cursor()
        cursor.execute(
            "INSERT INTO order_items (order_id, product_id, quantity, price) VALUES (?, ?, ?, ?)",
            (order_id, product_id, quantity, price)
        )

    def update_product_stock(self, product_id, new_stock):
        cursor = self.conn.cursor()
        cursor.execute(
            "UPDATE products SET stock=? WHERE id=?",
            (new_stock, product_id)
        )

    def commit(self):
        self.conn.commit()
