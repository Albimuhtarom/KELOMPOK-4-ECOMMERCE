from datetime import datetime

class OrderService:
    def __init__(self, user_id, order_repository):
        self.user_id = user_id
        self.order_repo = order_repository

    def checkout(self, cart_items, payment_method, discount=0):
        # Hitung total
        total = sum(item.product.price * item.quantity for item in cart_items) - discount

        # Proses pembayaran (DIP)
        payment_method.pay(total)

        # Simpan order
        order_id = self.order_repo.create_order(
            self.user_id,
            total,
            datetime.now().isoformat()
        )

        # Simpan item & update stok
        for item in cart_items:
            self.order_repo.add_order_item(
                order_id,
                item.product.id,
                item.quantity,
                item.product.price
            )

            new_stock = item.product.stock - item.quantity
            self.order_repo.update_product_stock(
                item.product.id,
                new_stock
            )

        self.order_repo.commit()
        return order_id


