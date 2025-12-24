class VoucherService:
    def __init__(self, voucher_repository):
        self.voucher_repository = voucher_repository

    def apply_voucher(self, code, total):
        voucher = self.voucher_repository.find_by_code(code)

        if not voucher:
            raise ValueError("Voucher tidak ditemukan")

        if not voucher.is_valid():
            raise ValueError("Voucher tidak valid atau sudah expired")

        discount = voucher.calculate_discount(total)
        final_total = total - discount

        return discount, final_total