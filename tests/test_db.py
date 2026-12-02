import sqlite3

import pytest


def test_36_shelves_created(conn):
    assert conn.execute("SELECT COUNT(*) FROM shelves").fetchone()[0] == 36


def test_quantity_cannot_be_negative_in_schema(conn):  # AC-4 at database level
    conn.execute("INSERT INTO products(stock_code, name, quantity) VALUES ('100', 'KOVA', 10)")
    with pytest.raises(sqlite3.IntegrityError):
        conn.execute("UPDATE products SET quantity = -1 WHERE stock_code = '100'")
