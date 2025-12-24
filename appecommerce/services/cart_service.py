class CartService:
    def __init__(self, user_id, product_repository, cart_repository):
        self.user_id = user_id
        self.product_repo = product_repository
        self.cart_repo = cart_repository

    def add_to_cart(self, product_id, quantity):
        product = self.product_repo.get_by_id(product_id)

        if not product:
            raise ValueError("Produk tidak ditemukan")

        if quantity > product.stock:
            raise ValueError("Stok tidak cukup")

        self.cart_repo.add(self.user_id, product_id, quantity)

    def get_cart_items(self):
        return self.cart_repo.get_by_user(self.user_id)

    def clear_cart(self):
        self.cart_repo.clear(self.user_id)
