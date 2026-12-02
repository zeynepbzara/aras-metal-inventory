"""Database layer for the Aras Metal Inventory MVP (SQLite).

WBS 1.2.2 - Data model & application architecture.
Tables: users, products, shelves, stock_movements, settings.
"""
import os
import sqlite3

DEFAULT_DB = os.environ.get("ARAS_DB", os.path.join(os.path.dirname(__file__), "..", "data", "aras_metal.db"))
SHELF_COUNT = 36
DEFAULT_SHELF_CAPACITY = 150  # units per shelf (confirmed with the store manager)

SCHEMA = """
CREATE TABLE IF NOT EXISTS users (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    username      TEXT    NOT NULL UNIQUE,
    password_hash TEXT    NOT NULL,
    role          TEXT    NOT NULL CHECK (role IN ('manager', 'staff'))
);

CREATE TABLE IF NOT EXISTS shelves (
    code     TEXT    PRIMARY KEY,               -- e.g. R01 .. R36
    capacity INTEGER NOT NULL CHECK (capacity > 0)
);

CREATE TABLE IF NOT EXISTS products (
    stock_code  TEXT    PRIMARY KEY,            -- unique SKU (Stok Kodu)
    item_code   TEXT,                           -- Mal Kodu
    name        TEXT    NOT NULL,
    product_group TEXT,
    color       TEXT,
    quantity    INTEGER NOT NULL DEFAULT 0 CHECK (quantity >= 0),   -- never negative
    shelf_code  TEXT    REFERENCES shelves(code)
);

CREATE TABLE IF NOT EXISTS stock_movements (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    stock_code  TEXT    NOT NULL REFERENCES products(stock_code),
    movement    TEXT    NOT NULL CHECK (movement IN ('IN', 'OUT')),
    quantity    INTEGER NOT NULL CHECK (quantity > 0),
    username    TEXT,
    note        TEXT,
    created_at  TEXT    NOT NULL DEFAULT (datetime('now', 'localtime'))
);

CREATE TABLE IF NOT EXISTS settings (
    key   TEXT PRIMARY KEY,
    value TEXT NOT NULL
);
"""


def connect(path: str = None) -> sqlite3.Connection:
    """Open a connection with foreign keys on and rows as dicts."""
    path = path or DEFAULT_DB
    if path != ":memory:":
        os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    conn = sqlite3.connect(path, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db(conn: sqlite3.Connection, shelf_capacity: int = DEFAULT_SHELF_CAPACITY) -> None:
    """Create tables and the 36 shelves (R01..R36) if they do not exist."""
    conn.executescript(SCHEMA)
    for i in range(1, SHELF_COUNT + 1):
        conn.execute("INSERT OR IGNORE INTO shelves(code, capacity) VALUES (?, ?)", (f"R{i:02d}", shelf_capacity))
    conn.commit()
