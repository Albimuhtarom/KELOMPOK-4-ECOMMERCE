import sqlite3
from datetime import datetime
from entities.voucher import Voucher

class VoucherRepository:
    def __init__(self, db_name="ecommerce.db"):
        self.db_name = db_name

    def find_by_code(self, code):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()

        cursor.execute("""
            SELECT code, discount_percent, expired_date, is_active
            FROM vouchers
            WHERE code = ?
        """, (code,))

        row = cursor.fetchone()
        conn.close()

        if row:
            return Voucher(
                code=row[0],
                discount_percent=row[1],
                expired_date=datetime.strptime(row[2], "%Y-%m-%d").date(),
                is_active=bool(row[3])
            )
        return None