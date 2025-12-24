from database.database import init_db

# ===== Repositories =====
from repositories.user_repository import UserRepository
from repositories.product_repository import ProductRepository
from repositories.cart_repository import CartRepositorySQLite
from repositories.order_repository import OrderRepositorySQLite
from repositories.voucher_repository import VoucherRepository

# ===== Services =====
from services.user_service import UserService
from services.product_service import ProductService
from services.cart_service import CartService
from services.order_service import OrderService
from services.voucher_service import VoucherService

# ===== Payment =====
from services.payment_service import CashPayment, EWalletPayment


def main():
    init_db()

    # ===== Dependency Injection =====
    user_repo = UserRepository()
    product_repo = ProductRepository()
    cart_repo = CartRepositorySQLite()
    order_repo = OrderRepositorySQLite()
    voucher_repo = VoucherRepository()

    user_service = UserService(user_repo)
    product_service = ProductService(product_repo)
    voucher_service = VoucherService(voucher_repo)

    print("=== Selamat datang di SimpleEcom ===")

    # ===== Login / Register =====
    while True:
        print("\n1. Register")
        print("2. Login")
        choice = input("Pilih (1/2): ")

        try:
            if choice == "1":
                user = user_service.register(
                    input("Nama: "),
                    input("Email: "),
                    input("Password: ")
                )
                break

            elif choice == "2":
                user = user_service.login(
                    input("Email: "),
                    input("Password: ")
                )
                break

            else:
                print("Pilihan tidak valid")

        except ValueError as e:
            print(e)

    # ===== User Scoped Services =====
    cart_service = CartService(user.id, product_repo, cart_repo)
    order_service = OrderService(user.id, order_repo)

    # ===== Seed Produk =====
    if not product_service.list_products():
        product_service.add_product("Laptop", 5_000_000, 10)
        product_service.add_product("Mouse", 300_000, 50)
        product_service.add_product("Keyboard", 500_000, 30)

    # ===== Menu =====
    while True:
        print("\n=== Menu ===")
        print("1. Lihat Produk")
        print("2. Tambah ke Keranjang")
        print("3. Lihat Keranjang")
        print("4. Checkout")
        print("5. Logout")

        choice = input("Pilih: ")

        if choice == "1":
            for p in product_service.list_products():
                print(f"{p.id}. {p.name} - Rp{p.price:,.0f}, {p.stock} stock")

        elif choice == "2":
            cart_service.add_to_cart(
                int(input("ID Produk: ")),
                int(input("Jumlah: "))
            )

        elif choice == "3":
            items = cart_service.get_cart_items()
            if not items:
                print("Keranjang kosong")
            else:
                total = 0
                for i in items:
                    subtotal = i.product.price * i.quantity
                    total += subtotal
                    print(f"{i.product.name} x{i.quantity} = Rp{subtotal:,.0f}")
                print(f"Total: Rp{total:,.0f}")

        elif choice == "4":
            items = cart_service.get_cart_items()
            if not items:
                print("Keranjang kosong")
                continue

            print("\nMetode Pembayaran")
            print("1. Cash")
            print("2. E-Wallet")
            payment = CashPayment() if input("Pilih: ") == "1" else EWalletPayment()

            # Hitung total sebelum voucher
            total = sum(i.product.price * i.quantity for i in items)

            # ===== Voucher OPTIONAL =====
            voucher_code = input("Kode Voucher (Enter jika tidak ada): ")
            discount = 0
            if voucher_code.strip():
                try:
                    discount, final_total = voucher_service.apply_voucher(voucher_code, total)
                    total = final_total
                    print(f"Voucher diterapkan! Diskon: Rp{discount:,.0f}")
                except ValueError as e:
                    print(f"Error voucher: {e}")
                    discount = 0
            
            # ===== Checkout =====
            order_id = order_service.checkout(items, payment, discount)
            cart_service.clear_cart()
            print(f"Checkout berhasil! Order ID: {order_id}, Total: Rp{total:,.0f}")

        elif choice == "5":
            break

if __name__ == "__main__":
    main()
