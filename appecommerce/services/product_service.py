from entities.product import Product
from interfaces.product_interface import ProductRepositoryInterface

class ProductService:
    def __init__(self, product_repository: ProductRepositoryInterface):
        self.repo = product_repository

    def list_products(self):
        return self.repo.get_all()

    def add_product(self, name, price, stock):
        if price <= 0:
            raise ValueError("Harga harus lebih dari 0")
        if stock < 0:
            raise ValueError("Stock tidak boleh negatif")

        product = Product(None, name, price, stock)
        return self.repo.add(product)
