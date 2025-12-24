from database.database import get_connection
from entities.product import Product
from interfaces.product_interface import ProductRepositoryInterface

class ProductRepository(ProductRepositoryInterface):

    def __init__(self):
        self.conn = get_connection()

    def add(self, product):
        cursor = self.conn.cursor()
        cursor.execute(
            "INSERT INTO products (name, price, stock) VALUES (?, ?, ?)",
            (product.name, product.price, product.stock)
        )
        self.conn.commit()
        product.id = cursor.lastrowid
        return product

    def get_all(self):
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM products")
        rows = cursor.fetchall()
        return [Product(row["id"], row["name"], row["price"], row["stock"]) for row in rows]

    def get_by_id(self, product_id):
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM products WHERE id=?", (product_id,))
        row = cursor.fetchone()
        if row:
            return Product(row["id"], row["name"], row["price"], row["stock"])
        return None

    def update_stock(self, product_id, new_stock):
        cursor = self.conn.cursor()
        cursor.execute(
            "UPDATE products SET stock=? WHERE id=?",
            (new_stock, product_id)
        )
        self.conn.commit()
