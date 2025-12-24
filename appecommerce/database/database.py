# database/database.py
import sqlite3

def get_connection():
    conn = sqlite3.connect("ecommerce.db")
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_connection()
    cursor = conn.cursor()
    # User table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT UNIQUE,
            password TEXT
        )
    """)
    # Product table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            price INT,
            stock INTEGER
        )
    """)
    # Cart table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS cart (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            product_id INTEGER,
            quantity INTEGER
        )
    """)
    # Orders table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            total INT,
            order_date TEXT
        )
    """)
    # Order items table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS order_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            order_id INTEGER,
            product_id INTEGER,
            quantity INTEGER,
            price INT
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS vouchers (
    code TEXT PRIMARY KEY,
    discount_percent REAL,
    expired_date TEXT,
    is_active INTEGER

    

        )

    """)
    
    # ===== Seed Voucher (jika belum ada) =====
    cursor.execute("""
        INSERT OR IGNORE INTO vouchers (code, discount_percent, expired_date, is_active)
        VALUES ('DISKON10', 10, '2026-12-31', 1)
    """)

    cursor.execute("""
        INSERT OR IGNORE INTO vouchers (code, discount_percent, expired_date, is_active)
        VALUES ('HEMAT50', 50, '2026-12-31', 1)
    """)
    
    conn.commit()
    conn.close()
