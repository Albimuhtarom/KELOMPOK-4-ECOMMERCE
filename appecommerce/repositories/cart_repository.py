from database.database import get_connection
from entities.cart_item import CartItem
from entities.product import Product
from interfaces.cart_interfaces import CartRepositoryInterface

class CartRepositorySQLite(CartRepositoryInterface):

    def __init__(self):
        self.conn = get_connection()

    def add(self, user_id, product_id, quantity):
        cursor = self.conn.cursor()
        cursor.execute(
            "INSERT INTO cart (user_id, product_id, quantity) VALUES (?, ?, ?)",
            (user_id, product_id, quantity)
        )
        self.conn.commit()

    def get_by_user(self, user_id):
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT c.id, p.id as product_id, p.name, p.price, c.quantity, p.stock
            FROM cart c
            JOIN products p ON c.product_id = p.id
            WHERE c.user_id=?
        """, (user_id,))
        rows = cursor.fetchall()

        items = []
        for row in rows:
            product = Product(
                row["product_id"],
                row["name"],
                row["price"],
                row["stock"]
            )
            items.append(CartItem(row["id"], product, row["quantity"]))
        return items

    def clear(self, user_id):
        cursor = self.conn.cursor()
        cursor.execute("DELETE FROM cart WHERE user_id=?", (user_id,))
        self.conn.commit()
